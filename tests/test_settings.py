import pytest
from pydantic import ValidationError

from harness_sdk.settings import HarnessSettings


def test_settings_reject_unknown_fields() -> None:
    with pytest.raises(ValidationError):
        HarnessSettings.model_validate(
            {
                "case_id": "case",
                "risk_tier": "T1",
                "model": {"deployment": "gpt", "surprise": True},
            }
        )

