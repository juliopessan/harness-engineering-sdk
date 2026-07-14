"""Azure AI Search retrieval adapter supporting API key or Managed Identity."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class AzureSearchRetriever:
    endpoint: str
    index_name: str
    api_key: str | None = None
    _client: Any | None = None

    def _get_client(self) -> Any:
        if self._client is not None:
            return self._client
        try:
            from azure.core.credentials import AzureKeyCredential
            from azure.identity import DefaultAzureCredential
            from azure.search.documents import SearchClient
        except ImportError as exc:
            raise RuntimeError("Install harness-engineering-sdk[azure]") from exc
        credential = AzureKeyCredential(self.api_key) if self.api_key else DefaultAzureCredential()
        self._client = SearchClient(self.endpoint, self.index_name, credential)
        return self._client

    def search(self, query: str, top: int = 5, filter: str | None = None) -> list[dict[str, Any]]:
        results = self._get_client().search(search_text=query, top=top, filter=filter)
        return [dict(item) for item in results]

