# Optional oscillator service

This standard-library Python service provides `/health`, `/modes`, and `/tone.wav` for local experiments. It is not required by the published Plate Laboratory: the browser uses Web Audio and creates WAV files locally.

```sh
python3 services/oscillator/oscillator_server.py 8765
curl http://127.0.0.1:8765/health
curl -o mode.wav 'http://127.0.0.1:8765/tone.wav?n=2&m=3&base=110&wave=sine&dur=2'
```

The service binds to loopback by default. Set `OSCILLATOR_HOST` only when a controlled LAN deployment is intended. Browser CORS is disabled unless `OSCILLATOR_ALLOWED_ORIGINS` is set to a comma-separated exact-origin allowlist. Do not expose this service directly to the public internet without an authenticated reverse proxy.

The current waveform endpoint uses a bounded idealized mode-frequency model. It is suitable for local audio demonstrations and is deliberately documented as a model rather than a physical plate measurement.
