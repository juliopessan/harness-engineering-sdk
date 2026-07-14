from pathlib import Path

from harness_sdk.cli import create_case


def test_create_case(tmp_path: Path) -> None:
    target = create_case("Migration Factory", "data-migration", tmp_path)
    assert target.name == "migration-factory"
    assert (target / "case.yaml").exists()
    assert (target / "project-intake.md").exists()

