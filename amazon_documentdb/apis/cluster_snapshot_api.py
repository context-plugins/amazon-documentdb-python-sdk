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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_cluster_snapshot_error import CreateClusterSnapshotErrorBody, create_cluster_snapshot_error_mapper
from ..errors.delete_cluster_snapshot_error import DeleteClusterSnapshotErrorBody, delete_cluster_snapshot_error_mapper
from ..errors.get_cluster_snapshot_error import GetClusterSnapshotErrorBody, get_cluster_snapshot_error_mapper
from ..errors.list_cluster_snapshots_error import ListClusterSnapshotsErrorBody, list_cluster_snapshots_error_mapper
from ..models.cluster_snapshot_request import ClusterSnapshotRequest, ClusterSnapshotRequestDict
from ..models.create_cluster_snapshot_output import CreateClusterSnapshotOutput
from ..models.delete_cluster_snapshot_output import DeleteClusterSnapshotOutput
from ..models.get_cluster_snapshot_output import GetClusterSnapshotOutput
from ..models.list_cluster_snapshots_output import ListClusterSnapshotsOutput
from ..server.server import Server


class ClusterSnapshotApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClusterSnapshotApiWithRawResponse(client, server, auth)

    def create_cluster_snapshot(
        self,
        *,
        body: ClusterSnapshotRequest | ClusterSnapshotRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateClusterSnapshotOutput:
        """Creates a snapshot of an elastic cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_cluster_snapshot(body=body, request_options=request_options))

    def delete_cluster_snapshot(
        self, snapshot_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteClusterSnapshotOutput:
        """Delete an elastic cluster snapshot.

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_cluster_snapshot(snapshot_arn, request_options=request_options))

    def get_cluster_snapshot(
        self, snapshot_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetClusterSnapshotOutput:
        """Returns information about a specific elastic cluster snapshot

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_cluster_snapshot(snapshot_arn, request_options=request_options))

    def list_cluster_snapshots(
        self,
        *,
        cluster_arn: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        snapshot_type: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListClusterSnapshotsOutput:
        """Returns information about snapshots for a specified elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            next_token: A pagination token provided by a previous request. If this parameter is specified, the response
                includes only records beyond this token, up to the value specified by max-results. If there is no more
                data in the responce, the nextToken will not be returned.
            max_results: The maximum number of elastic cluster snapshot results to receive in the response.
            snapshot_type: The type of cluster snapshots to be returned. You can specify one of the following values:
                automated - Return all cluster snapshots that Amazon DocumentDB has automatically created for your
                Amazon Web Services account. manual - Return all cluster snapshots that you have manually created for
                your Amazon Web Services account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_cluster_snapshots(
                cluster_arn=cluster_arn,
                next_token=next_token,
                max_results=max_results,
                snapshot_type=snapshot_type,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ClusterSnapshotApiWithRawResponse:
        return self._with_raw_response


class AsyncClusterSnapshotApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClusterSnapshotApiWithRawResponse(client, server, auth)

    async def create_cluster_snapshot(
        self,
        *,
        body: ClusterSnapshotRequest | ClusterSnapshotRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateClusterSnapshotOutput:
        """Creates a snapshot of an elastic cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_cluster_snapshot(body=body, request_options=request_options))

    async def delete_cluster_snapshot(
        self, snapshot_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteClusterSnapshotOutput:
        """Delete an elastic cluster snapshot.

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_cluster_snapshot(snapshot_arn, request_options=request_options)
        )

    async def get_cluster_snapshot(
        self, snapshot_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetClusterSnapshotOutput:
        """Returns information about a specific elastic cluster snapshot

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_cluster_snapshot(snapshot_arn, request_options=request_options))

    async def list_cluster_snapshots(
        self,
        *,
        cluster_arn: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        snapshot_type: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListClusterSnapshotsOutput:
        """Returns information about snapshots for a specified elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            next_token: A pagination token provided by a previous request. If this parameter is specified, the response
                includes only records beyond this token, up to the value specified by max-results. If there is no more
                data in the responce, the nextToken will not be returned.
            max_results: The maximum number of elastic cluster snapshot results to receive in the response.
            snapshot_type: The type of cluster snapshots to be returned. You can specify one of the following values:
                automated - Return all cluster snapshots that Amazon DocumentDB has automatically created for your
                Amazon Web Services account. manual - Return all cluster snapshots that you have manually created for
                your Amazon Web Services account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_cluster_snapshots(
                cluster_arn=cluster_arn,
                next_token=next_token,
                max_results=max_results,
                snapshot_type=snapshot_type,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncClusterSnapshotApiWithRawResponse:
        return self._with_raw_response


class ClusterSnapshotApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cluster_snapshot(
        self,
        *,
        body: ClusterSnapshotRequest | ClusterSnapshotRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateClusterSnapshotOutput, CreateClusterSnapshotErrorBody]:
        """Creates a snapshot of an elastic cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshot"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterSnapshotRequest | ClusterSnapshotRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateClusterSnapshotOutput],
            error_mapper=create_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    def delete_cluster_snapshot(
        self, snapshot_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteClusterSnapshotOutput, DeleteClusterSnapshotErrorBody]:
        """Delete an elastic cluster snapshot.

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshot/{snapshotArn}"
            ),
            path_params=[param[str]("snapshotArn", snapshot_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteClusterSnapshotOutput],
            error_mapper=delete_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    def get_cluster_snapshot(
        self, snapshot_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetClusterSnapshotOutput, GetClusterSnapshotErrorBody]:
        """Returns information about a specific elastic cluster snapshot

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshot/{snapshotArn}"
            ),
            path_params=[param[str]("snapshotArn", snapshot_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetClusterSnapshotOutput],
            error_mapper=get_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    def list_cluster_snapshots(
        self,
        *,
        cluster_arn: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        snapshot_type: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClusterSnapshotsOutput, ListClusterSnapshotsErrorBody]:
        """Returns information about snapshots for a specified elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            next_token: A pagination token provided by a previous request. If this parameter is specified, the response
                includes only records beyond this token, up to the value specified by max-results. If there is no more
                data in the responce, the nextToken will not be returned.
            max_results: The maximum number of elastic cluster snapshot results to receive in the response.
            snapshot_type: The type of cluster snapshots to be returned. You can specify one of the following values:
                automated - Return all cluster snapshots that Amazon DocumentDB has automatically created for your
                Amazon Web Services account. manual - Return all cluster snapshots that you have manually created for
                your Amazon Web Services account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshots"
            ),
            query_params=[
                param[str | None]("clusterArn", cluster_arn),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("snapshotType", snapshot_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListClusterSnapshotsOutput],
            error_mapper=list_cluster_snapshots_error_mapper,
            request_options=request_options,
        )


class AsyncClusterSnapshotApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cluster_snapshot(
        self,
        *,
        body: ClusterSnapshotRequest | ClusterSnapshotRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateClusterSnapshotOutput, CreateClusterSnapshotErrorBody]:
        """Creates a snapshot of an elastic cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshot"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterSnapshotRequest | ClusterSnapshotRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateClusterSnapshotOutput],
            error_mapper=create_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    async def delete_cluster_snapshot(
        self, snapshot_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteClusterSnapshotOutput, DeleteClusterSnapshotErrorBody]:
        """Delete an elastic cluster snapshot.

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshot/{snapshotArn}"
            ),
            path_params=[param[str]("snapshotArn", snapshot_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteClusterSnapshotOutput],
            error_mapper=delete_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    async def get_cluster_snapshot(
        self, snapshot_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetClusterSnapshotOutput, GetClusterSnapshotErrorBody]:
        """Returns information about a specific elastic cluster snapshot

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshot/{snapshotArn}"
            ),
            path_params=[param[str]("snapshotArn", snapshot_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetClusterSnapshotOutput],
            error_mapper=get_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    async def list_cluster_snapshots(
        self,
        *,
        cluster_arn: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        snapshot_type: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClusterSnapshotsOutput, ListClusterSnapshotsErrorBody]:
        """Returns information about snapshots for a specified elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            next_token: A pagination token provided by a previous request. If this parameter is specified, the response
                includes only records beyond this token, up to the value specified by max-results. If there is no more
                data in the responce, the nextToken will not be returned.
            max_results: The maximum number of elastic cluster snapshot results to receive in the response.
            snapshot_type: The type of cluster snapshots to be returned. You can specify one of the following values:
                automated - Return all cluster snapshots that Amazon DocumentDB has automatically created for your
                Amazon Web Services account. manual - Return all cluster snapshots that you have manually created for
                your Amazon Web Services account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshots"
            ),
            query_params=[
                param[str | None]("clusterArn", cluster_arn),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("snapshotType", snapshot_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListClusterSnapshotsOutput],
            error_mapper=list_cluster_snapshots_error_mapper,
            request_options=request_options,
        )
