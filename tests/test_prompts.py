from pathlib import Path

from harness_sdk.prompts import PromptRegistry


def test_prompt_registry(tmp_path: Path) -> None:
    prompt_dir = tmp_path / "mapper"
    prompt_dir.mkdir()
    (prompt_dir / "1.0.0.txt").write_text("Map $source", encoding="utf-8")
    prompt = PromptRegistry(tmp_path).get("mapper", "1.0.0")
    assert prompt.render(source="customers") == "Map customers"
    assert len(prompt.digest) == 64

