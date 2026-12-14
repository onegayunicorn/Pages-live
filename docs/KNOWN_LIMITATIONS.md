# Known limitations

- The free-edge Rayleigh–Ritz solution is numerical and basis-dependent; it is not a substitute for laboratory modal testing.
- Particle settling is a visual approximation with controlled damping and amplitude-gradient attraction. It does not model grain friction, airflow, plate support hardware, or measured acceleration.
- The optional Python oscillator uses an idealized bounded mode-frequency model and is not required for the static site.
- GitHub Pages cannot run Python, Docker, or the sandbox API. The Pages artifact intentionally excludes service source and tests.
- This sandbox has no full graphical browser session, so release validation uses syntax, numerical, static build, HTTP, and Python service tests rather than claiming interactive visual QA.
