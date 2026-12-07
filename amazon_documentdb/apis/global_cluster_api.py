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
from ..errors.create_global_cluster_error import CreateGlobalClusterErrorBody, create_global_cluster_error_mapper
from ..errors.delete_global_cluster_error import DeleteGlobalClusterErrorBody, delete_global_cluster_error_mapper
from ..errors.describe_global_clusters_error import (
    DescribeGlobalClustersErrorBody,
    describe_global_clusters_error_mapper,
)
from ..errors.modify_global_cluster_error import ModifyGlobalClusterErrorBody, modify_global_cluster_error_mapper
from ..models.action_create_global_cluster_request import (
    ActionCreateGlobalClusterRequest,
    ActionCreateGlobalClusterRequestDict,
)
from ..models.action_delete_global_cluster_request import (
    ActionDeleteGlobalClusterRequest,
    ActionDeleteGlobalClusterRequestDict,
)
from ..models.action_describe_global_clusters_request import (
    ActionDescribeGlobalClustersRequest,
    ActionDescribeGlobalClustersRequestDict,
)
from ..models.action_modify_global_cluster_request import (
    ActionModifyGlobalClusterRequest,
    ActionModifyGlobalClusterRequestDict,
)
from ..server.server import Server


class GlobalClusterApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GlobalClusterApiWithRawResponse(client, server, auth)

    def create_global_cluster(
        self,
        body: ActionCreateGlobalClusterRequest | ActionCreateGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon DocumentDB global cluster that can span multiple multiple Amazon Web Services Regions. The
        global cluster contains one primary cluster with read-write capability, and up-to 10 read-only secondary
        clusters. Global clusters uses storage-based fast replication across regions with latencies less than one
        second, using dedicated infrastructure with no impact to your workload’s performance. You can create a global
        cluster that is initially empty, and then add a primary and a secondary to it. Or you can specify an existing
        cluster during the create operation, and this cluster becomes the primary of the global cluster. This action
        only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault GlobalClusterAlreadyExistsFault; GlobalClusterQuotaExceededFault;
                InvalidDBClusterStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_global_cluster(body, request_options=request_options))

    def delete_global_cluster(
        self,
        body: ActionDeleteGlobalClusterRequest | ActionDeleteGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a global cluster. The primary and secondary clusters must already be detached or deleted before
        attempting to delete a global cluster. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalClusterNotFoundFault InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_global_cluster(body, request_options=request_options))

    def describe_global_clusters(
        self,
        body: ActionDescribeGlobalClustersRequest | ActionDescribeGlobalClustersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about Amazon DocumentDB global clusters. This API supports pagination. This action only
        applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalClusterNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_global_clusters(body, request_options=request_options))

    def modify_global_cluster(
        self,
        body: ActionModifyGlobalClusterRequest | ActionModifyGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modify a setting for an Amazon DocumentDB global cluster. You can change one or more configuration parameters
        (for example: deletion protection), or the global cluster identifier by specifying these parameters and the new
        values in the request. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalClusterNotFoundFault InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_global_cluster(body, request_options=request_options))

    @property
    def with_raw_response(self) -> GlobalClusterApiWithRawResponse:
        return self._with_raw_response


class AsyncGlobalClusterApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGlobalClusterApiWithRawResponse(client, server, auth)

    async def create_global_cluster(
        self,
        body: ActionCreateGlobalClusterRequest | ActionCreateGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon DocumentDB global cluster that can span multiple multiple Amazon Web Services Regions. The
        global cluster contains one primary cluster with read-write capability, and up-to 10 read-only secondary
        clusters. Global clusters uses storage-based fast replication across regions with latencies less than one
        second, using dedicated infrastructure with no impact to your workload’s performance. You can create a global
        cluster that is initially empty, and then add a primary and a secondary to it. Or you can specify an existing
        cluster during the create operation, and this cluster becomes the primary of the global cluster. This action
        only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault GlobalClusterAlreadyExistsFault; GlobalClusterQuotaExceededFault;
                InvalidDBClusterStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_global_cluster(body, request_options=request_options))

    async def delete_global_cluster(
        self,
        body: ActionDeleteGlobalClusterRequest | ActionDeleteGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a global cluster. The primary and secondary clusters must already be detached or deleted before
        attempting to delete a global cluster. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalClusterNotFoundFault InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_global_cluster(body, request_options=request_options))

    async def describe_global_clusters(
        self,
        body: ActionDescribeGlobalClustersRequest | ActionDescribeGlobalClustersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about Amazon DocumentDB global clusters. This API supports pagination. This action only
        applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalClusterNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_global_clusters(body, request_options=request_options))

    async def modify_global_cluster(
        self,
        body: ActionModifyGlobalClusterRequest | ActionModifyGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modify a setting for an Amazon DocumentDB global cluster. You can change one or more configuration parameters
        (for example: deletion protection), or the global cluster identifier by specifying these parameters and the new
        values in the request. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GlobalClusterNotFoundFault InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_global_cluster(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGlobalClusterApiWithRawResponse:
        return self._with_raw_response


class GlobalClusterApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_global_cluster(
        self,
        body: ActionCreateGlobalClusterRequest | ActionCreateGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGlobalClusterErrorBody]:
        """Creates an Amazon DocumentDB global cluster that can span multiple multiple Amazon Web Services Regions. The
        global cluster contains one primary cluster with read-write capability, and up-to 10 read-only secondary
        clusters. Global clusters uses storage-based fast replication across regions with latencies less than one
        second, using dedicated infrastructure with no impact to your workload’s performance. You can create a global
        cluster that is initially empty, and then add a primary and a secondary to it. Or you can specify an existing
        cluster during the create operation, and this cluster becomes the primary of the global cluster. This action
        only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateGlobalClusterRequest | ActionCreateGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_global_cluster_error_mapper,
            request_options=request_options,
        )

    def delete_global_cluster(
        self,
        body: ActionDeleteGlobalClusterRequest | ActionDeleteGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGlobalClusterErrorBody]:
        """Deletes a global cluster. The primary and secondary clusters must already be detached or deleted before
        attempting to delete a global cluster. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteGlobalClusterRequest | ActionDeleteGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_global_cluster_error_mapper,
            request_options=request_options,
        )

    def describe_global_clusters(
        self,
        body: ActionDescribeGlobalClustersRequest | ActionDescribeGlobalClustersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGlobalClustersErrorBody]:
        """Returns information about Amazon DocumentDB global clusters. This API supports pagination. This action only
        applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeGlobalClusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeGlobalClustersRequest | ActionDescribeGlobalClustersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_global_clusters_error_mapper,
            request_options=request_options,
        )

    def modify_global_cluster(
        self,
        body: ActionModifyGlobalClusterRequest | ActionModifyGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyGlobalClusterErrorBody]:
        """Modify a setting for an Amazon DocumentDB global cluster. You can change one or more configuration parameters
        (for example: deletion protection), or the global cluster identifier by specifying these parameters and the new
        values in the request. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyGlobalClusterRequest | ActionModifyGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_global_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncGlobalClusterApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_global_cluster(
        self,
        body: ActionCreateGlobalClusterRequest | ActionCreateGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGlobalClusterErrorBody]:
        """Creates an Amazon DocumentDB global cluster that can span multiple multiple Amazon Web Services Regions. The
        global cluster contains one primary cluster with read-write capability, and up-to 10 read-only secondary
        clusters. Global clusters uses storage-based fast replication across regions with latencies less than one
        second, using dedicated infrastructure with no impact to your workload’s performance. You can create a global
        cluster that is initially empty, and then add a primary and a secondary to it. Or you can specify an existing
        cluster during the create operation, and this cluster becomes the primary of the global cluster. This action
        only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateGlobalClusterRequest | ActionCreateGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_global_cluster_error_mapper,
            request_options=request_options,
        )

    async def delete_global_cluster(
        self,
        body: ActionDeleteGlobalClusterRequest | ActionDeleteGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGlobalClusterErrorBody]:
        """Deletes a global cluster. The primary and secondary clusters must already be detached or deleted before
        attempting to delete a global cluster. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteGlobalClusterRequest | ActionDeleteGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_global_cluster_error_mapper,
            request_options=request_options,
        )

    async def describe_global_clusters(
        self,
        body: ActionDescribeGlobalClustersRequest | ActionDescribeGlobalClustersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGlobalClustersErrorBody]:
        """Returns information about Amazon DocumentDB global clusters. This API supports pagination. This action only
        applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeGlobalClusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeGlobalClustersRequest | ActionDescribeGlobalClustersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_global_clusters_error_mapper,
            request_options=request_options,
        )

    async def modify_global_cluster(
        self,
        body: ActionModifyGlobalClusterRequest | ActionModifyGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyGlobalClusterErrorBody]:
        """Modify a setting for an Amazon DocumentDB global cluster. You can change one or more configuration parameters
        (for example: deletion protection), or the global cluster identifier by specifying these parameters and the new
        values in the request. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyGlobalClusterRequest | ActionModifyGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_global_cluster_error_mapper,
            request_options=request_options,
        )
