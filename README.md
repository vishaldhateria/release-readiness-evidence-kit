# Release Readiness Evidence Kit

> **NOT APPROVED FOR PUBLIC RELEASE** — private review artifact using fictional organizations and synthetic data only.

A small release-control product that converts gate evidence into an auditable GO/NO_GO decision plus rollback and replay instructions.

## Quick start

```bash
uv sync --extra dev
uv run pytest -q
uv run ruff check .
uv run mypy
uv run release-readiness examples/release_manifest.json --output output/report.json
uv run python scripts/scan_secrets.py
```

The CLI is deterministic and offline. Generated evidence is written to `output/`, which is ignored. See `docs/architecture.md`, `docs/data-contract.md`, and `docs/testing.md`.

## Boundaries

This is an implemented reference toolkit, not a claim about production deployments or outcomes. It does not replace accountable human approval. All examples are intentionally synthetic.
