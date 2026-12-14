# Oscillator API

The optional local service listens on `127.0.0.1:8765` by default.

- `GET /health` returns `{ "ok": true }`.
- `GET /modes?base=110` returns bounded mode pairs and frequencies.
- `GET /tone.wav?n=2&m=3&base=110&wave=sine&dur=2` returns mono 16-bit PCM WAV.

Inputs are bounded to mode indices 1–8, base frequency 40–500 Hz, duration 0.1–10 seconds, and the waveform set `sine`, `triangle`, `square`, `saw`. Responses include `Cache-Control: no-store`. CORS responses are emitted only for origins listed in `OSCILLATOR_ALLOWED_ORIGINS`.

The endpoint is an audio/model service, not a Docker dependency and not a replacement for the browser solver. GitHub Pages users should use the browser engine.
