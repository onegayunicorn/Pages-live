# Integrated Package Forge Tools

This directory integrates the three browser-local tools supplied in `package-forge.zip` without rewriting their source files:

- `Forge.html` — offline AI Build Console with projects, engine adapters, build queue, health, bridge policy, decisions, and state transfer.
- `packageforge-scrapper.html` — authorized URL/package inspector with scraper jobs, manifest handoff, package forge stages, ZIP export, JSON report, and artifact downloads.
- `PackageForge.html` — Unity Android Builder with dashboard, projects, editor/preview, assets, native APIs, builds, artifacts, templates, runtime, and settings.
- `index.html` — repository-local hub linking to all three tools.

Open the hub from `http://localhost:8765/package-forge/` when the repository is served locally. The original tool pages intentionally retain their browser-local state and CDN dependencies.

## Test scope

The integration test exercises every visible view in all three tools, every offline operation that can be run without user credentials or uploaded external packages, all simulated build pipelines, package generation/export/report flows, native API simulations, editor preview, and artifact/state operations. URL scraping is tested only against the repository’s own local HTTP endpoint and never against an unowned external target.

## Safety boundaries

These are browser simulations and local processing consoles. The scraper’s authorization check remains part of the workflow. Network-backed engine adapters are not enabled by default and no external API token is configured. Android signing/build operations that require host SDKs or private signing material remain gated and are not falsely reported as completed.
