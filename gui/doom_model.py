"""Render the supplied Tripo mask into the QPainter HUD."""
from pathlib import Path

import numpy as np
from PyQt6 import sip
from PyQt6.QtGui import QColor, QImage, QMatrix4x4, QOffscreenSurface, QOpenGLContext, QSurfaceFormat, QVector3D
from PyQt6.QtOpenGL import (QOpenGLBuffer, QOpenGLFramebufferObject, QOpenGLShader,
                            QOpenGLShaderProgram, QOpenGLTexture, QOpenGLVersionFunctionsFactory,
                            QOpenGLVersionProfile)

from core.model_preview import read_accessor, read_glb


ASSET = Path(__file__).resolve().parents[1] / "public" / "assets" / "doom" / "avatar.glb"
_GL_FLOAT = 0x1406
_GL_UNSIGNED_INT = 0x1405
_GL_TRIANGLES = 0x0004
_GL_DEPTH_TEST = 0x0B71
_GL_COLOR_AND_DEPTH = 0x4100

_VERTEX_SHADER = """
#version 120
attribute vec3 position;
attribute vec3 normal;
attribute vec2 uv;
uniform float jaw;
uniform float width;
uniform mat4 orbit;
varying vec3 original;
varying vec3 surfaceNormal;
varying vec2 st;

void main() {
    original = position;
    surfaceNormal = normal;
    st = uv;
    vec3 p = position;
    // Rotate the chin plate about a hinge behind the mouth. The short blend
    // along the seam opens the aperture while the upper mask stays fixed.
    float seam = 0.352 - 0.010 * smoothstep(0.015, 0.075, abs(p.x));
    float mask = (1.0 - smoothstep(0.078, 0.149, abs(p.x))) *
                 smoothstep(0.12, 0.225, p.z) * smoothstep(0.10, 0.18, p.y);
    float lower = 1.0 - smoothstep(seam - 0.014, seam + 0.001, p.y);
    float angle = 0.153 * jaw * mask * lower;
    float c = cos(angle), s = sin(angle);
    vec2 pivot = vec2(0.323, 0.105);
    vec2 arm = p.yz - pivot;
    p.yz = pivot + vec2(c * arm.x - s * arm.y, s * arm.x + c * arm.y);
    surfaceNormal.yz = vec2(c * normal.y - s * normal.z, s * normal.y + c * normal.z);

    // Rounded and spread vowels move just the corners of the aperture.
    float lip = 1.0 - smoothstep(0.006, 0.035, abs(original.y - seam));
    float corners = smoothstep(0.024, 0.066, abs(p.x));
    p.x += sign(p.x) * 0.013 * width * mask * lip * corners * jaw;
    // Keep the mouth and eye masks in model space, then turn the entire mesh.
    vec3 posed = (orbit * vec4(p - vec3(0.0, 0.5, 0.0), 1.0)).xyz;
    surfaceNormal = mat3(orbit) * surfaceNormal;
    gl_Position = vec4(posed.xy * 1.80, -posed.z, 1.0);
}
"""

_FRAGMENT_SHADER = """
#version 120
uniform sampler2D albedo;
uniform vec3 eyeColor;
uniform float power;
uniform float jaw;
varying vec3 original;
varying vec3 surfaceNormal;
varying vec2 st;

void main() {
    vec3 n = normalize(surfaceNormal);
    vec3 base = texture2D(albedo, st).rgb;
    float light = 0.73 + 0.38 * max(0.0, dot(n, normalize(vec3(-0.30, 0.60, 0.80))));
    float x = abs(original.x);
    float seam = 0.352 - 0.010 * smoothstep(0.015, 0.075, x);
    float cavity = smoothstep(seam - 0.021, seam - 0.010, original.y) *
                   (1.0 - smoothstep(seam - 0.005, seam + 0.002, original.y)) *
                   (1.0 - smoothstep(0.055, 0.091, x)) * smoothstep(0.19, 0.24, original.z);
    vec3 color = mix(base * light, vec3(0.012, 0.018, 0.016), cavity * smoothstep(0.02, 0.50, jaw));

    float eyeX = (x - 0.112) / 0.044;
    float eyeY = (original.y - 0.550 - (x - 0.112) * 0.29) / 0.012;
    float distanceToEye = eyeX * eyeX + eyeY * eyeY;
    float onFace = smoothstep(0.14, 0.20, original.z);
    float glow = exp(-distanceToEye * 0.52) * onFace;
    float core = exp(-distanceToEye * 3.0) * onFace;
    color += power * (0.48 * glow * eyeColor + 0.73 * core * mix(eyeColor, vec3(1.0), 0.68));
    gl_FragColor = vec4(color, 1.0);
}
"""


def _load_asset(path: Path):
    doc, binary = read_glb(path)
    primitive = doc["meshes"][0]["primitives"][0]
    attributes = primitive["attributes"]
    vertices = np.column_stack([
        read_accessor(doc, binary, attributes[name], columns, {5126: "<f4"})
        for name, columns in (("POSITION", 3), ("NORMAL", 3), ("TEXCOORD_0", 2))
    ])
    indices = read_accessor(doc, binary, primitive["indices"], 1, {5123: "<u2", 5125: "<u4"})
    indices = indices.astype("<u4")
    material = doc["materials"][primitive["material"]]["pbrMetallicRoughness"]
    source = doc["textures"][material["baseColorTexture"]["index"]]["source"]
    view = doc["bufferViews"][doc["images"][source]["bufferView"]]
    start = view.get("byteOffset", 0)
    texture = QImage.fromData(bytes(binary[start:start + view["byteLength"]]))
    if texture.isNull() or indices.max() >= len(vertices):
        raise ValueError("Invalid Doom avatar geometry or texture")
    return vertices, indices, texture


class DoomModel:
    """Offscreen OpenGL with a cached frame for the shared Qt canvas."""

    def __init__(self):
        fmt = QSurfaceFormat()
        fmt.setVersion(2, 1)
        self._context = QOpenGLContext()
        self._context.setFormat(fmt)
        if not self._context.create():
            raise RuntimeError("Could not create an OpenGL context for Doom")
        self._surface = QOffscreenSurface()
        self._surface.setFormat(self._context.format())
        self._surface.create()
        self._framebuffer = None
        self._frame_key = None
        self._frame = QImage()
        saved_context = QOpenGLContext.currentContext()
        saved_surface = saved_context.surface() if saved_context is not None else None
        if not self._context.makeCurrent(self._surface):
            raise RuntimeError("Could not activate Doom's OpenGL context")
        try:
            self._initialize()
        finally:
            self._restore_context(saved_context, saved_surface)

    def _restore_context(self, context, surface):
        self._context.doneCurrent()
        if context is not None and surface is not None:
            context.makeCurrent(surface)

    def _initialize(self):
        profile = QOpenGLVersionProfile()
        profile.setVersion(2, 1)
        self._gl = QOpenGLVersionFunctionsFactory.get(profile, self._context)
        if self._gl is None or not self._gl.initializeOpenGLFunctions():
            raise RuntimeError("Doom requires desktop OpenGL 2.1")
        self._program = QOpenGLShaderProgram()
        if not (self._program.addShaderFromSourceCode(QOpenGLShader.ShaderTypeBit.Vertex, _VERTEX_SHADER)
                and self._program.addShaderFromSourceCode(QOpenGLShader.ShaderTypeBit.Fragment, _FRAGMENT_SHADER)
                and self._program.link()):
            raise RuntimeError(self._program.log())
        vertices, indices, texture = _load_asset(ASSET)
        self._vertices = QOpenGLBuffer()
        self._indices = QOpenGLBuffer(QOpenGLBuffer.Type.IndexBuffer)
        for buffer, data in ((self._vertices, vertices), (self._indices, indices)):
            if not buffer.create() or not buffer.bind():
                raise RuntimeError("Could not upload Doom's mesh")
            buffer.allocate(sip.voidptr(data.ctypes.data), data.nbytes)
        self._index_count = indices.size
        self._texture = QOpenGLTexture(texture)
        self._texture.setMinificationFilter(QOpenGLTexture.Filter.LinearMipMapLinear)
        self._texture.setMagnificationFilter(QOpenGLTexture.Filter.Linear)

    def render(self, size: int, jaw: float, width: float, power: float, color: QColor,
               *, yaw: float = 0.0, pitch: float = 0.0) -> QImage:
        # Approximate poses to subpixel precision so a stationary HUD only blits a QImage.
        key = (size, round(jaw, 2), round(width, 2), round(power, 2), color.rgb(),
               round(yaw, 2), round(pitch, 2))
        if key == self._frame_key:
            return self._frame
        saved_context = QOpenGLContext.currentContext()
        saved_surface = saved_context.surface() if saved_context is not None else None
        if not self._context.makeCurrent(self._surface):
            raise RuntimeError("Could not activate Doom's OpenGL context")
        try:
            if self._framebuffer is None or self._framebuffer.width() != size:
                self._framebuffer = QOpenGLFramebufferObject(size, size, QOpenGLFramebufferObject.Attachment.Depth)
            if not self._framebuffer.bind() or not self._program.bind():
                raise RuntimeError("Could not render Doom's frame")
            try:
                self._texture.bind(0)
                self._vertices.bind()
                self._indices.bind()
                for name, offset, columns in (("position", 0, 3), ("normal", 12, 3), ("uv", 24, 2)):
                    self._program.enableAttributeArray(name)
                    self._program.setAttributeBuffer(name, _GL_FLOAT, offset, columns, 32)
                self._program.setUniformValue("albedo", 0)
                self._program.setUniformValue("jaw", float(jaw))
                self._program.setUniformValue("width", float(width))
                self._program.setUniformValue("power", float(power))
                self._program.setUniformValue("eyeColor", QVector3D(color.redF(), color.greenF(), color.blueF()))
                orbit = QMatrix4x4()
                orbit.rotate(pitch, 1.0, 0.0, 0.0)
                orbit.rotate(yaw, 0.0, 1.0, 0.0)
                self._program.setUniformValue("orbit", orbit)
                self._gl.glViewport(0, 0, size, size)
                self._gl.glEnable(_GL_DEPTH_TEST)
                self._gl.glClearColor(0.0, 0.0, 0.0, 0.0)
                self._gl.glClear(_GL_COLOR_AND_DEPTH)
                self._gl.glDrawElements(_GL_TRIANGLES, self._index_count, _GL_UNSIGNED_INT, sip.voidptr(0, 0))
                frame = self._framebuffer.toImage()
                if frame.isNull():
                    raise RuntimeError("Doom's framebuffer returned no image")
                self._frame, self._frame_key = frame, key
            finally:
                self._program.release()
                self._framebuffer.release()
        finally:
            self._restore_context(saved_context, saved_surface)
        return self._frame
