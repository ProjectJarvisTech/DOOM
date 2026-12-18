"""Read the buffers and mesh attributes of a self-contained GLB."""
import json
import struct
from pathlib import Path

import numpy as np


def read_glb(path: Path) -> tuple[dict, memoryview]:
    raw = path.read_bytes()
    if len(raw) < 28 or struct.unpack_from("<4sII", raw) != (b"glTF", 2, len(raw)):
        raise ValueError("Invalid GLB header.")
    size, kind = struct.unpack_from("<I4s", raw, 12)
    if kind != b"JSON" or size > min(8_000_000, len(raw) - 28):
        raise ValueError("Unsupported GLB metadata.")
    doc = json.loads(raw[20:20 + size])
    start = 20 + size
    length, kind = struct.unpack_from("<I4s", raw, start)
    if kind != b"BIN\0" or start + 8 + length > len(raw):
        raise ValueError("Missing GLB geometry.")
    return doc, memoryview(raw)[start + 8:start + 8 + length]


def read_accessor(doc, binary, index, width, kinds):
    item = doc["accessors"][index]
    dtype = np.dtype(kinds[item["componentType"]])
    view = doc["bufferViews"][item["bufferView"]]
    step = view.get("byteStride", width * dtype.itemsize)
    offset = item.get("byteOffset", 0)
    count = item["count"]
    if (view["buffer"] != 0 or "sparse" in item or not 0 < count <= 6_000_000
            or offset < 0 or step < width * dtype.itemsize
            or offset + (count - 1) * step + width * dtype.itemsize > view["byteLength"]):
        raise ValueError("Unsupported geometry storage.")
    return np.ndarray((count, width), dtype, buffer=binary,
                      offset=view.get("byteOffset", 0) + offset,
                      strides=(step, dtype.itemsize))
