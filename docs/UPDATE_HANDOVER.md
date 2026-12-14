# Plate Laboratory update handover

The supplied Plate Laboratory source was integrated without replacing the existing Pages-live portal or sandbox API. The public page is `simulations/plate-laboratory.html`; the optional Python source is under `services/oscillator/`. The original supplied files are retained under `docs/archive/`.

The browser solver now presents separate simply-supported degenerate modes and uses damped particle velocity plus low-amplitude gradient attraction. The build copies only `simulations/` into `dist/`, while the Python service remains local-only and is not a GitHub Pages dependency.

Validation is covered by the existing 13 regression tests plus the plate solver, simulation integration, and oscillator tests. The remaining limitations are the absence of a full graphical browser session and a live rootless-Docker target in this sandbox; these are recorded in `docs/KNOWN_LIMITATIONS.md` rather than represented as completed milestones.
