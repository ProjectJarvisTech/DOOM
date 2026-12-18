"""Optional Fish Audio character voice for the Doom Special."""
from __future__ import annotations

import asyncio
from io import BytesIO
import time
import wave

import httpx

from . import audio


class FishDoomTTS:
    voice = "Doctor Doom"
    label = "Doctor Doom (Fish Audio)"
    speak_continuously = True
    supports_trace = True
    MODEL = "s2.1-pro-free"
    REFERENCE = "9459702ce5d74ac09f8fc1b5cc3fb2d3"

    def __init__(self, key, fallback, log):
        self._key = key
        self._fallback = fallback
        self._log = log
        self._retry_at = 0.0

    async def warmup(self, log):
        await self._fallback.warmup(log)

    def has_local_clip(self, text):
        return time.monotonic() < self._retry_at and self._fallback.has_local_clip(text)

    async def _render(self, text, trace, segment):
        size_limit = 12 * 1024 * 1024
        data = bytearray()
        if trace is not None:
            trace.mark("fish_request_start", segment=segment)
        async with asyncio.timeout(8), httpx.AsyncClient() as client:
            async with client.stream(
                "POST", "https://api.fish.audio/v1/tts",
                headers={"Authorization": f"Bearer {self._key}", "model": self.MODEL},
                json={"text": text, "reference_id": self.REFERENCE, "format": "wav",
                      "sample_rate": audio.SPEAKER_RATE, "latency": "balanced"},
            ) as response:
                response.raise_for_status()
                async for part in response.aiter_bytes():
                    if not data and trace is not None:
                        trace.mark("fish_first_audio", segment=segment)
                    if len(data) + len(part) > size_limit:
                        raise ValueError("Fish Audio response exceeds the playback limit")
                    data.extend(part)
        pcm = await asyncio.to_thread(self._read_wav, data)
        if trace is not None:
            trace.mark("fish_pcm_ready", segment=segment)
        return pcm

    @staticmethod
    def _read_wav(data):
        # The response carries the sample rate and channel count. Check these
        # before passing it to the existing PCM playback path.
        with wave.open(BytesIO(data), "rb") as source:
            if (source.getframerate(), source.getnchannels(), source.getsampwidth()) != (
                    audio.SPEAKER_RATE, 1, 2):
                raise ValueError("Unexpected Fish Audio sample format")
            pcm = source.readframes(source.getnframes())
        if not pcm or len(pcm) % 2:
            raise ValueError("Fish Audio returned incomplete speech")
        return pcm

    async def speak(self, text, *, trace=None, segment_id=0):
        if not text.strip():
            return
        if time.monotonic() >= self._retry_at:
            try:
                pcm = await self._render(text, trace, segment_id)
            except (httpx.HTTPError, TimeoutError, ValueError, wave.Error, EOFError):
                # Buffer one response before emitting so fallback cannot replay
                # speech that already reached the listener.
                self._retry_at = time.monotonic() + 60
                self._log("SYS: Fish Audio voice unavailable. Using the existing Deep-Vocal voice.")
            else:
                for piece in audio.chunk(pcm, ms=40):
                    yield piece
                return
        async for piece in self._fallback.speak(text, trace=trace, segment_id=segment_id):
            yield piece
