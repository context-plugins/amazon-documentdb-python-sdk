from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_amazon_document_db_with_mongo_db_compatibility_cluster_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_document_db_with_mongo_db_compatibility_cluster_api.resolve(path)
