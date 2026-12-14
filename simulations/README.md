# Plate Laboratory

`plate-laboratory.html` is a browser-native simulation that runs from GitHub Pages or a local file/server without the Python service. It includes:

- Free-edge Rayleigh–Ritz plate modes and an exact simply-supported comparison.
- Material, side length, thickness, particle count, damping/settling, and amplitude controls.
- Particle-on-plate visualization with pause/reset controls.
- Two-state particle-in-a-box probability visualization.
- Browser Web Audio playback and WAV export.
- CSV, JSON results, and portable settings export/import.

Open [`plate-laboratory.html`](plate-laboratory.html) directly. The optional Python oscillator is documented separately under [`../services/oscillator/`](../services/oscillator/).

## Scientific scope

The free-edge calculation is a Rayleigh–Ritz approximation to thin-plate theory. The simply-supported calculation is the exact square-plate expression. Grain movement is a controlled visual approximation that attracts particles toward low-amplitude regions; it is not a calibrated granular-flow experiment. Frequencies are model outputs, not measured resonances of a particular physical plate.
