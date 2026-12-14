# Release notes — Plate Laboratory integration

## 2026-12-14

Added the standalone Plate Laboratory at `/simulations/plate-laboratory.html`, linked from the existing portal and included in the Pages build. Added an optional standard-library oscillator service under `services/oscillator/`, rollback copies of the supplied sources, physics/API/integration documentation, and numerical/static regression tests.

The simply-supported solver now retains degenerate `(n,m)` and `(m,n)` entries separately. Grain movement uses damped velocity and low-amplitude gradient attraction rather than unbounded random walking. The public simulation remains independent of the Python service.

Not claimed as complete: live browser visual testing, experimental plate calibration, and live rootless-Docker or public oscillator deployment. These require a real target host/browser and remain documented limitations.
