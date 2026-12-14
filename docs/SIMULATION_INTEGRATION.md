# Simulation integration

The Plate Laboratory is published at `/simulations/plate-laboratory.html` and linked from the existing sandboxd portal. `scripts/build-pages.mjs` copies the `simulations/` directory into `dist/`; it does not copy `services/`, tests, or private runtime configuration.

GitHub Pages serves static files only. It cannot run `oscillator_server.py`, the sandbox API, Docker, or persistent containers. The laboratory therefore defaults to browser-native Web Audio and remains usable without a server. The Python oscillator is an optional loopback/local-LAN service for users who want server-generated WAV responses.

The root portal, Operations dashboard, publisher, COPS site, Sovereign Terminals site, sandbox API, Docker files, and existing navigation remain in place. The simulation link opens in a separate tab so existing portal tab state and publisher behavior are not changed.

## Local checks

```sh
npm run check
python3 -m unittest discover -s tests -p 'oscillator.test.py'
```

A Pages build should contain `dist/simulations/plate-laboratory.html` and should not contain `dist/services/`.
