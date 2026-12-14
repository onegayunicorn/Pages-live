#!/usr/bin/env python3
"""
Oscillator server module. Standard library only, so Termux needs no pip installs.

Run:    python oscillator_server.py            (127.0.0.1:8765)
Open:   http://127.0.0.1:8765/

Endpoints
  GET /health                      -> {"ok": true}
  GET /modes                       -> mode pairs with frequencies (JSON)
  GET /tone.wav?n=2&m=3&base=110&wave=sine&dur=2
  GET /                            -> tiny test page with play buttons

Frequency model: f(n,m) = base * (n^2 + m^2) / 5, so mode (1,2) plays at `base`.
That scaling matches an ideal simply-supported square plate. It is a model, not a
measurement of any real plate.
"""
import io
import math
import struct
import sys
import wave
from functools import lru_cache
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
import json
import os

RATE = 22050            # low rate keeps CPU and memory small
MAX_DUR = 10.0          # seconds; 10 s is about 440 KB of audio
FMIN, FMAX = 40.0, 2000.0
AMP = 0.45              # hard volume ceiling, kids may use headphones
FADE = 0.02             # 20 ms fade in/out, prevents clicks
WAVES = ("sine", "triangle", "square", "saw")


def shape(w, phase):
    """phase in [0,1)."""
    if w == "sine":
        return math.sin(2 * math.pi * phase)
    if w == "triangle":
        return 4 * abs(phase - 0.5) - 1
    if w == "square":
        return 0.7 if phase < 0.5 else -0.7   # softened so it is less harsh
    return 2 * phase - 1                       # saw


def mode_freq(n, m, base):
    f = base * (n * n + m * m) / 5.0
    return min(max(f, FMIN), FMAX)


@lru_cache(maxsize=32)
def render(freq, wave_name, dur):
    total = int(RATE * dur)
    fade = max(1, int(RATE * FADE))
    step = freq / RATE
    phase = 0.0
    frames = bytearray()
    pack = struct.Struct("<h").pack
    for i in range(total):
        env = 1.0
        if i < fade:
            env = i / fade
        elif i > total - fade:
            env = (total - i) / fade
        s = shape(wave_name, phase) * AMP * env
        frames += pack(int(s * 32767))
        phase += step
        if phase >= 1.0:
            phase -= 1.0
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(bytes(frames))
    return buf.getvalue()


def clamp_int(q, key, lo, hi, default):
    try:
        v = int(q.get(key, [default])[0])
    except ValueError:
        raise ValueError(f"{key} must be an integer")
    if not lo <= v <= hi:
        raise ValueError(f"{key} must be {lo} to {hi}")
    return v


def clamp_float(q, key, lo, hi, default):
    try:
        v = float(q.get(key, [default])[0])
    except ValueError:
        raise ValueError(f"{key} must be a number")
    if not lo <= v <= hi:
        raise ValueError(f"{key} must be {lo} to {hi}")
    return v


PAGE = """<!doctype html><meta name=viewport content="width=device-width,initial-scale=1">
<title>Oscillator</title>
<body style="font:18px Georgia;background:#0d1019;color:#e9e4d6;padding:16px">
<h2>Oscillator test</h2>
<p>n <input id=n type=number value=2 min=1 max=8> m <input id=m type=number value=3 min=1 max=8></p>
<p>wave <select id=w><option>sine<option>triangle<option>square<option>saw</select></p>
<p><button style="font-size:20px;padding:12px 20px" onclick="p()">Play 2 s</button></p>
<audio id=a></audio>
<script>
function p(){var a=document.getElementById('a');
a.src='/tone.wav?n='+n.value+'&m='+m.value+'&wave='+w.value+'&dur=2&t='+Date.now();a.play()}
</script>"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        sys.stderr.write("%s\n" % (fmt % args))

    def origin(self):
        request_origin = self.headers.get("Origin")
        allowed = {item.strip() for item in os.environ.get("OSCILLATOR_ALLOWED_ORIGINS", "").split(",") if item.strip()}
        return request_origin if request_origin in allowed else None

    def send(self, code, ctype, body, extra=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        origin = self.origin()
        if origin:
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")
        self.end_headers()
        self.wfile.write(body)

    def err(self, code, msg):
        self.send(code, "application/json", json.dumps({"error": msg}).encode())

    def do_OPTIONS(self):
        origin = self.origin()
        if not origin:
            return self.send(403, "application/json", b'{"error":"origin not allowed"}')
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", origin)
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Vary", "Origin")
        self.end_headers()

    def do_GET(self):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        try:
            if u.path == "/":
                return self.send(200, "text/html; charset=utf-8", PAGE.encode())
            if u.path == "/health":
                return self.send(200, "application/json", b'{"ok": true}')
            if u.path == "/modes":
                base = clamp_float(q, "base", 40, 500, 110)
                out = [
                    {"n": a, "m": b, "hz": round(mode_freq(a, b, base), 2)}
                    for a in range(1, 6) for b in range(a + 1, 7)
                ]
                return self.send(200, "application/json", json.dumps(out).encode())
            if u.path == "/tone.wav":
                n = clamp_int(q, "n", 1, 8, 2)
                m = clamp_int(q, "m", 1, 8, 3)
                base = clamp_float(q, "base", 40, 500, 110)
                dur = clamp_float(q, "dur", 0.1, MAX_DUR, 2)
                w = q.get("wave", ["sine"])[0]
                if w not in WAVES:
                    raise ValueError("wave must be one of " + ", ".join(WAVES))
                f = mode_freq(n, m, base)
                data = render(round(f, 2), w, round(dur, 2))
                return self.send(200, "audio/wav", data, {"X-Freq-Hz": f"{f:.2f}"})
            return self.err(404, "not found")
        except ValueError as e:
            return self.err(400, str(e))
        except Exception as e:  # keep the server alive on any bug
            return self.err(500, f"internal error: {e}")


def main():
    host = os.environ.get("OSCILLATOR_HOST", "127.0.0.1")
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    srv = ThreadingHTTPServer((host, port), Handler)
    print(f"Oscillator server on http://{host}:{port}/  (Ctrl+C to stop)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
