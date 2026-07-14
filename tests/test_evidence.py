from pathlib import Path

from harness_sdk.evidence import ReleaseEvidence


def test_release_evidence(tmp_path: Path) -> None:
    evidence = ReleaseEvidence.create(
        "case", "1.0.0", "abc", "0.3.0", True, 0.95, {"tests": True}, {"model": "x"}
    )
    target = evidence.write(tmp_path / "evidence.json")
    assert target.exists()
    assert evidence.is_releasable()

