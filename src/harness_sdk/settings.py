"""Validated configuration shared by case applications."""

from __future__ import annotations

from pathlib import Path

import yaml
from pydantic import BaseModel, ConfigDict, Field


class RuntimeSettings(BaseModel):
    model_config = ConfigDict(extra="forbid")
    timeout_seconds: int = Field(default=60, ge=1, le=600)
    retry_budget: int = Field(default=2, ge=0, le=10)
    max_steps: int = Field(default=8, ge=1, le=100)


class ModelSettings(BaseModel):
    model_config = ConfigDict(extra="forbid")
    provider: str = "azure_openai"
    deployment: str
    temperature: float = Field(default=0.0, ge=0.0, le=2.0)
    max_output_tokens: int = Field(default=2_000, ge=1)


class PolicySettings(BaseModel):
    model_config = ConfigDict(extra="forbid")
    deny_pii: bool = True
    allowed_tools: frozenset[str] = frozenset()


class HarnessSettings(BaseModel):
    model_config = ConfigDict(extra="forbid")
    case_id: str = Field(min_length=1)
    risk_tier: str = Field(pattern=r"^T[0-3]$")
    runtime: RuntimeSettings = RuntimeSettings()
    model: ModelSettings
    policy: PolicySettings = PolicySettings()

    @classmethod
    def from_yaml(cls, path: str | Path) -> HarnessSettings:
        data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
        return cls.model_validate(data)

