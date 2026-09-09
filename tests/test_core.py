import json
from pathlib import Path

from release_readiness.core import build_evidence_report, evaluate_manifest


def fixture():
    return json.loads((Path(__file__).parents[1] / "examples/release_manifest.json").read_text())


def test_blocks_release_when_any_required_gate_fails():
    result = evaluate_manifest(fixture())
    assert result["decision"] == "NO_GO"
    assert result["failed_gates"] == ["failure_path"]


def test_evidence_report_is_deterministic():
    assert build_evidence_report(fixture()) == build_evidence_report(fixture())
    assert build_evidence_report(fixture())["rollback"]["owner"] == "release-commander"


def test_all_clear_manifest_is_go():
    manifest = fixture()
    manifest["gates"]["failure_path"]["status"] = "pass"
    assert evaluate_manifest(manifest)["decision"] == "GO"
