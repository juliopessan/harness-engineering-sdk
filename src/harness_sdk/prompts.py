"""Immutable, content-addressed prompt registry."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path
from string import Template


@dataclass(frozen=True, slots=True)
class Prompt:
    name: str
    version: str
    content: str

    @property
    def digest(self) -> str:
        return hashlib.sha256(self.content.encode()).hexdigest()

    def render(self, **variables: str) -> str:
        return Template(self.content).substitute(variables)


class PromptRegistry:
    def __init__(self, root: str | Path) -> None:
        self.root = Path(root)

    def get(self, name: str, version: str) -> Prompt:
        path = self.root / name / f"{version}.txt"
        if not path.is_file():
            raise KeyError(f"prompt not found: {name}@{version}")
        return Prompt(name=name, version=version, content=path.read_text(encoding="utf-8"))

