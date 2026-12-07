from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.create_db_cluster_snapshot_error import (
    CreateDbClusterSnapshotErrorBody,
    create_db_cluster_snapshot_error_mapper,
)
from ..errors.delete_db_cluster_snapshot_error import (
    DeleteDbClusterSnapshotErrorBody,
    delete_db_cluster_snapshot_error_mapper,
)
from ..errors.describe_db_cluster_snapshots_error import (
    DescribeDbClusterSnapshotsErrorBody,
    describe_db_cluster_snapshots_error_mapper,
)
from ..models.action_create_db_cluster_snapshot_request import (
    ActionCreateDbClusterSnapshotRequest,
    ActionCreateDbClusterSnapshotRequestDict,
)
from ..models.action_delete_db_cluster_snapshot_request import (
    ActionDeleteDbClusterSnapshotRequest,
    ActionDeleteDbClusterSnapshotRequestDict,
)
from ..models.action_describe_db_cluster_snapshots_request import (
    ActionDescribeDbClusterSnapshotsRequest,
    ActionDescribeDbClusterSnapshotsRequestDict,
)
from ..server.server import Server


class DbClusterSnapshotApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DbClusterSnapshotApiWithRawResponse(client, server, auth)

    def create_db_cluster_snapshot(
        self,
        body: ActionCreateDbClusterSnapshotRequest | ActionCreateDbClusterSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a snapshot of a cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault DBClusterSnapshotAlreadyExistsFault; InvalidDBClusterSnapshotStateFault;
                InvalidDBClusterStateFault; SnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_db_cluster_snapshot(body, request_options=request_options))

    def delete_db_cluster_snapshot(
        self,
        body: ActionDeleteDbClusterSnapshotRequest | ActionDeleteDbClusterSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cluster snapshot. If the snapshot is being copied, the copy operation is terminated. The cluster
        snapshot must be in the available state to be deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault InvalidDBClusterSnapshotStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_db_cluster_snapshot(body, request_options=request_options))

    def describe_db_cluster_snapshots(
        self,
        body: ActionDescribeDbClusterSnapshotsRequest | ActionDescribeDbClusterSnapshotsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about cluster snapshots. This API operation supports pagination.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_cluster_snapshots(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DbClusterSnapshotApiWithRawResponse:
        return self._with_raw_response


class AsyncDbClusterSnapshotApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDbClusterSnapshotApiWithRawResponse(client, server, auth)

    async def create_db_cluster_snapshot(
        self,
        body: ActionCreateDbClusterSnapshotRequest | ActionCreateDbClusterSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a snapshot of a cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault DBClusterSnapshotAlreadyExistsFault; InvalidDBClusterSnapshotStateFault;
                InvalidDBClusterStateFault; SnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_db_cluster_snapshot(body, request_options=request_options))

    async def delete_db_cluster_snapshot(
        self,
        body: ActionDeleteDbClusterSnapshotRequest | ActionDeleteDbClusterSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cluster snapshot. If the snapshot is being copied, the copy operation is terminated. The cluster
        snapshot must be in the available state to be deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault InvalidDBClusterSnapshotStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_db_cluster_snapshot(body, request_options=request_options))

    async def describe_db_cluster_snapshots(
        self,
        body: ActionDescribeDbClusterSnapshotsRequest | ActionDescribeDbClusterSnapshotsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about cluster snapshots. This API operation supports pagination.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_db_cluster_snapshots(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDbClusterSnapshotApiWithRawResponse:
        return self._with_raw_response


class DbClusterSnapshotApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_cluster_snapshot(
        self,
        body: ActionCreateDbClusterSnapshotRequest | ActionCreateDbClusterSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbClusterSnapshotErrorBody]:
        """Creates a snapshot of a cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDbClusterSnapshotRequest | ActionCreateDbClusterSnapshotRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_db_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    def delete_db_cluster_snapshot(
        self,
        body: ActionDeleteDbClusterSnapshotRequest | ActionDeleteDbClusterSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbClusterSnapshotErrorBody]:
        """Deletes a cluster snapshot. If the snapshot is being copied, the copy operation is terminated. The cluster
        snapshot must be in the available state to be deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbClusterSnapshotRequest | ActionDeleteDbClusterSnapshotRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_db_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    def describe_db_cluster_snapshots(
        self,
        body: ActionDescribeDbClusterSnapshotsRequest | ActionDescribeDbClusterSnapshotsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterSnapshotsErrorBody]:
        """Returns information about cluster snapshots. This API operation supports pagination.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbClusterSnapshotsRequest | ActionDescribeDbClusterSnapshotsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_cluster_snapshots_error_mapper,
            request_options=request_options,
        )


class AsyncDbClusterSnapshotApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_cluster_snapshot(
        self,
        body: ActionCreateDbClusterSnapshotRequest | ActionCreateDbClusterSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbClusterSnapshotErrorBody]:
        """Creates a snapshot of a cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDbClusterSnapshotRequest | ActionCreateDbClusterSnapshotRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_db_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    async def delete_db_cluster_snapshot(
        self,
        body: ActionDeleteDbClusterSnapshotRequest | ActionDeleteDbClusterSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbClusterSnapshotErrorBody]:
        """Deletes a cluster snapshot. If the snapshot is being copied, the copy operation is terminated. The cluster
        snapshot must be in the available state to be deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbClusterSnapshotRequest | ActionDeleteDbClusterSnapshotRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_db_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    async def describe_db_cluster_snapshots(
        self,
        body: ActionDescribeDbClusterSnapshotsRequest | ActionDescribeDbClusterSnapshotsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterSnapshotsErrorBody]:
        """Returns information about cluster snapshots. This API operation supports pagination.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbClusterSnapshotsRequest | ActionDescribeDbClusterSnapshotsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_cluster_snapshots_error_mapper,
            request_options=request_options,
        )
