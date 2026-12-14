import importlib.util
import io
import json
import os
import pathlib
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
from threading import Thread

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("oscillator_server", ROOT / "services/oscillator/oscillator_server.py")
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class OscillatorTests(unittest.TestCase):
    def test_mode_frequency_and_wav_header(self):
        self.assertEqual(MOD.mode_freq(1, 2, 110), 110)
        payload = MOD.render(110.0, "sine", 0.25)
        self.assertEqual(payload[:4], b"RIFF")
        self.assertEqual(payload[8:12], b"WAVE")
        with MOD.wave.open(io.BytesIO(payload), "rb") as wav:
            self.assertEqual(wav.getnchannels(), 1)
            self.assertEqual(wav.getsampwidth(), 2)
            self.assertEqual(wav.getframerate(), MOD.RATE)
            self.assertEqual(wav.getnframes(), int(MOD.RATE * 0.25))

    def test_invalid_wave_is_rejected_by_model_contract(self):
        self.assertNotIn("noise", MOD.WAVES)
        with self.assertRaises(ValueError):
            MOD.clamp_float({"dur": ["11"]}, "dur", 0.1, MOD.MAX_DUR, 2)

    def test_health_and_cors(self):
        old = os.environ.get("OSCILLATOR_ALLOWED_ORIGINS")
        os.environ["OSCILLATOR_ALLOWED_ORIGINS"] = "https://example.test"
        server = ThreadingHTTPServer(("127.0.0.1", 0), MOD.Handler)
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f"http://127.0.0.1:{server.server_port}/health"
            request = urllib.request.Request(url, headers={"Origin": "https://example.test"})
            with urllib.request.urlopen(request) as response:
                self.assertEqual(json.loads(response.read()), {"ok": True})
                self.assertEqual(response.headers["Access-Control-Allow-Origin"], "https://example.test")
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)
            if old is None:
                os.environ.pop("OSCILLATOR_ALLOWED_ORIGINS", None)
            else:
                os.environ["OSCILLATOR_ALLOWED_ORIGINS"] = old


if __name__ == "__main__":
    unittest.main()
