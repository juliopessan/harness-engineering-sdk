"""Azure OpenAI adapter. Install the ``azure`` optional dependency."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

from harness_sdk.core import HarnessRequest


@dataclass(slots=True)
class AzureOpenAIModel:
    endpoint: str
    deployment: str
    api_version: str = "2024-10-21"
    api_key: str | None = None
    temperature: float = 0.0
    max_tokens: int = 2_000
    _client: Any | None = None

    @classmethod
    def with_managed_identity(
        cls, endpoint: str, deployment: str, **kwargs: Any
    ) -> AzureOpenAIModel:
        try:
            from azure.identity import DefaultAzureCredential, get_bearer_token_provider
            from openai import AzureOpenAI
        except ImportError as exc:
            raise RuntimeError("Install harness-engineering-sdk[azure]") from exc
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default"
        )
        instance = cls(endpoint=endpoint, deployment=deployment, **kwargs)
        instance._client = AzureOpenAI(
            azure_endpoint=endpoint,
            azure_ad_token_provider=token_provider,
            api_version=instance.api_version,
        )
        return instance

    def _get_client(self) -> Any:
        if self._client is not None:
            return self._client
        try:
            from openai import AzureOpenAI
        except ImportError as exc:
            raise RuntimeError("Install harness-engineering-sdk[azure]") from exc
        self._client = AzureOpenAI(
            azure_endpoint=self.endpoint,
            api_key=self.api_key or os.getenv("AZURE_OPENAI_API_KEY"),
            api_version=self.api_version,
        )
        return self._client

    def generate(self, request: HarnessRequest) -> str:
        response = self._get_client().chat.completions.create(
            model=self.deployment,
            messages=[{"role": "user", "content": request.content}],
            temperature=self.temperature,
            max_tokens=self.max_tokens,
        )
        content = response.choices[0].message.content
        if not content:
            raise ValueError("Azure OpenAI returned empty content")
        return str(content)
