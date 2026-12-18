"""The free Fish route should hand valid PCM to playback or fall back once."""
from io import BytesIO
import json
import unittest
from unittest.mock import Mock, patch
import wave

import httpx

from providers.tts_fish_doom import FishDoomTTS


class FishDoomTests(unittest.IsolatedAsyncioTestCase):
    async def test_free_model_uses_doctor_doom_reference_and_returns_pcm(self):
        pcm = b"\x01\x00" * 1200
        buffer = BytesIO()
        with wave.open(buffer, "wb") as stream:
            stream.setparams((1, 2, 24000, 0, "NONE", "not compressed"))
            stream.writeframes(pcm)

        def reply(request):
            self.assertEqual(request.url.host, "api.fish.audio")
            self.assertEqual(request.headers["model"], "s2.1-pro-free")
            self.assertEqual(request.headers["authorization"], "Bearer dummy-key")
            data = json.loads(request.content)
            self.assertEqual(data["reference_id"], "9459702ce5d74ac09f8fc1b5cc3fb2d3")
            self.assertEqual(data["sample_rate"], 24000)
            return httpx.Response(200, content=buffer.getvalue())

        client = httpx.AsyncClient(transport=httpx.MockTransport(reply))
        fallback = Mock()
        voice = FishDoomTTS("dummy-key", fallback, Mock())
        with patch("providers.tts_fish_doom.httpx.AsyncClient", return_value=client):
            self.assertEqual(b"".join([part async for part in voice.speak("Ready.")]), pcm)
        fallback.speak.assert_not_called()

    async def test_failed_free_request_uses_deep_vocal_without_paid_retry(self):
        async def fallback(text, **kwargs):
            yield text.encode()

        failed = Mock(return_value=httpx.Response(402))
        client = httpx.AsyncClient(transport=httpx.MockTransport(failed))
        voice = FishDoomTTS("dummy-key", Mock(speak=fallback), Mock())
        with patch("providers.tts_fish_doom.httpx.AsyncClient", return_value=client):
            self.assertEqual([part async for part in voice.speak("First.")], [b"First."])
            self.assertEqual([part async for part in voice.speak("Second.")], [b"Second."])
        failed.assert_called_once()
