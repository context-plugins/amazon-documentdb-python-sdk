from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.amazon_documentdb_api import AsyncAmazonDocumentdbApi
from .apis.cluster_api import AsyncClusterApi
from .apis.cluster_snapshot_api import AsyncClusterSnapshotApi
from .apis.db_cluster_api import AsyncDbClusterApi
from .apis.db_cluster_parameter_group_api import AsyncDbClusterParameterGroupApi
from .apis.db_cluster_snapshot_api import AsyncDbClusterSnapshotApi
from .apis.db_subnet_group_api import AsyncDbSubnetGroupApi
from .apis.event_subscription_api import AsyncEventSubscriptionApi
from .apis.global_cluster_api import AsyncGlobalClusterApi
from .apis.operations import AsyncOperations
from .apis.tag_api import AsyncTagApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonDocumentdbClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonDocumentdbClient(BaseAmazonDocumentdbClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonDocumentdbClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_DOCUMENTDB_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def amazon_documentdb_api(self) -> AsyncAmazonDocumentdbApi:
        return AsyncAmazonDocumentdbApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cluster_api(self) -> AsyncClusterApi:
        return AsyncClusterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cluster_snapshot_api(self) -> AsyncClusterSnapshotApi:
        return AsyncClusterSnapshotApi(self._raw_client, self._server, self._auth)

    @cached_property
    def db_cluster_api(self) -> AsyncDbClusterApi:
        return AsyncDbClusterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def db_cluster_parameter_group_api(self) -> AsyncDbClusterParameterGroupApi:
        return AsyncDbClusterParameterGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def db_cluster_snapshot_api(self) -> AsyncDbClusterSnapshotApi:
        return AsyncDbClusterSnapshotApi(self._raw_client, self._server, self._auth)

    @cached_property
    def db_subnet_group_api(self) -> AsyncDbSubnetGroupApi:
        return AsyncDbSubnetGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def event_subscription_api(self) -> AsyncEventSubscriptionApi:
        return AsyncEventSubscriptionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def global_cluster_api(self) -> AsyncGlobalClusterApi:
        return AsyncGlobalClusterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def tag_api(self) -> AsyncTagApi:
        return AsyncTagApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonDocumentdbClient
