from __future__ import annotations

from typing import Any

REQUIRED_GATES = ("dependency", "security", "permission", "failure_path")


def evaluate_manifest(manifest: dict[str, Any]) -> dict[str, Any]:
    gates = manifest.get("gates", {})
    failed = [name for name in REQUIRED_GATES if gates.get(name, {}).get("status") != "pass"]
    return {
        "release_id": manifest.get("release_id"),
        "decision": "GO" if not failed else "NO_GO",
        "failed_gates": failed,
        "gate_results": {name: gates.get(name, {"status": "missing"}) for name in REQUIRED_GATES},
    }


def build_evidence_report(manifest: dict[str, Any]) -> dict[str, Any]:
    return {
        **evaluate_manifest(manifest),
        "rollback": manifest["rollback"],
        "replay": manifest["replay"],
    }
