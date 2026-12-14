# Plate Laboratory Rollout — Execution Plan

**Repository:** `onegayunicorn/Pages-live`
**Working branch:** `main` (isolated clone at `/home/ubuntu/Pages-live-work`)
**Source archive:** `Pages-live-mainupdate.zip`
**Execution date:** 2026-12-14
**Release principle:** Preserve first. Validate second. Integrate third. Publish only after testing.

## 1. Baseline and source decisions

The target repository currently contains the self-contained sandboxd portal at `/`, the portal assets under `portal/`, the Docker-backed API under `sandbox/`, the COPS microsite, and the Sovereign Terminals static site. The baseline test suite passes **13/13** tests before changes. The repository is currently at commit `47990de547f9cecdeab55110cf3177d2be256515`.

The supplied archive contains the standalone `plate-laboratory.html`, `oscillator_server.py`, update notes, audit notes, and a full repository snapshot. The laboratory will be integrated as a new static module under `simulations/plate-laboratory.html`; the Python service will be copied to `services/oscillator/` as an optional local service. The existing root `index.html`, portal, sandbox API, Docker files, and published static sites will not be replaced by the supplied snapshot.

The archive's sandbox quota/dashboard proposal is documented as a future concern and is not copied into the API in this rollout: the target repository already has a tested API architecture, and the proposal's minimal code would regress authentication, routing, and security behavior if copied wholesale.

## 2. Implementation phases

### Phase A — Preserve and document

1. Record this plan and the baseline test output.
2. Create a rollback archive of the supplied laboratory and oscillator sources under `docs/archive/`.
3. Work in the cloned repository and preserve the current root portal and API files.
4. Inspect the supplied laboratory for solver, particle, quantum, audio, export, settings, and mobile behavior.

### Phase B — Scientific and functional hardening

1. Keep the browser-native laboratory self-contained and backend-independent.
2. Expose a small testable `PlateCore` API from the inline application without changing the public UI.
3. Correct mode labels and preserve degenerate modes as distinct sorted entries.
4. Add input validation and numerical regression tests for frequency scaling, simply-supported ordering, quantum normalization, and WAV headers.
5. Improve particle redistribution using controlled damping and nodal attraction while retaining reset/pause behavior.
6. Keep scientific limitations explicit: the free-edge solver is a Rayleigh–Ritz approximation and grain movement is a visual approximation, not an experimental measurement.

### Phase C — Repository integration

1. Add `simulations/plate-laboratory.html` and `simulations/README.md`.
2. Add `services/oscillator/oscillator_server.py`, `README.md`, and `requirements.txt`.
3. Update `scripts/build-pages.mjs` to include `simulations/` but not the Python service.
4. Add a Simulation Laboratory card/link to the existing root portal without restructuring its existing dashboard.
5. Add integration, physics, API, release, and known-limitations documentation.
6. Extend the Pages build/static checks so missing simulation assets fail early.

### Phase D — Automated validation

Run, in order:

```sh
npm test
node scripts/check-static.mjs
npm run build
node --test tests/*.test.mjs
python3 tests/oscillator.test.py
```

Also perform:

- JavaScript syntax checks for extracted/shared simulation code.
- Python compilation and unit tests.
- Static route and build artifact checks.
- Export checks for CSV, JSON, settings, and WAV structure.
- Repository regression checks for the existing portal, sandbox API, COPS, and Sovereign Terminals assets.
- A local HTTP smoke test of the built `dist/` output.
- Mobile-oriented markup/CSS checks and a browser-console review where available.

### Phase E — Release and rollback

1. Inspect `git diff`, generated build output, and test reports.
2. Create a complete ZIP release archive excluding `.git` and generated `dist/` unless the repository release convention requires it.
3. Update release notes and known limitations with actual results only.
4. Commit all source, tests, docs, archive copies, and release package with a descriptive message.
5. Push the commit to `origin/main` only after all checks pass.
6. Verify the remote branch points to the pushed commit and report the exact commit and artifact paths.

Rollback is limited to reverting the integration commit or removing the simulation navigation/build inclusion; the existing portal and sandbox API remain independently recoverable.

## 3. Files expected after implementation

```text
simulations/
  plate-laboratory.html
  README.md
services/oscillator/
  oscillator_server.py
  README.md
  requirements.txt
docs/
  PLATE_LABORATORY_EXECUTION_PLAN.md
  SIMULATION_INTEGRATION.md
  PLATE_PHYSICS.md
  OSCILLATOR_API.md
  RELEASE_NOTES.md
  KNOWN_LIMITATIONS.md
  archive/
    plate-laboratory-original.html
    oscillator_server-original.py
tests/
  plate-solver.test.mjs
  simulation.test.mjs
  oscillator.test.py
```

## 4. Acceptance gates

- **Scientific:** frequency scaling, ordering, mode labeling, quantum normalization, and WAV format tests pass; approximations and limitations are documented.
- **Functional:** the laboratory loads without a server, supports plate/quantum/sound/analysis views, exports data, persists settings, and handles reset/pause.
- **Integration:** the existing portal remains intact, the new link works, and the Pages build contains the laboratory while excluding private/service source from static output.
- **Release:** all automated checks pass, the build artifact is inspected, the rollback copies are retained, the release notes are accurate, and the pushed commit is verified.

## 5. Known environmental limits

The sandbox does not provide a full graphical browser session, so visual/mobile interaction testing will be represented by static checks and local HTTP smoke tests. The Python oscillator is an optional local service and is not required by GitHub Pages. A real rootless Docker host is not available for live service validation; existing API tests remain the regression gate for that subsystem.
