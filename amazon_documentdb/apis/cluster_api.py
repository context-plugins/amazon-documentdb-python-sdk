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
from ..errors.create_cluster_error import CreateClusterErrorBody, create_cluster_error_mapper
from ..errors.delete_cluster_error import DeleteClusterErrorBody, delete_cluster_error_mapper
from ..errors.get_cluster_error import GetClusterErrorBody, get_cluster_error_mapper
from ..errors.list_clusters_error import ListClustersErrorBody, list_clusters_error_mapper
from ..errors.update_cluster_error import UpdateClusterErrorBody, update_cluster_error_mapper
from ..models.cluster_request import ClusterRequest, ClusterRequestDict
from ..models.cluster_request_update_cluster import ClusterRequestUpdateCluster, ClusterRequestUpdateClusterDict
from ..models.create_cluster_output import CreateClusterOutput
from ..models.delete_cluster_output import DeleteClusterOutput
from ..models.get_cluster_output import GetClusterOutput
from ..models.list_clusters_output import ListClustersOutput
from ..models.update_cluster_output import UpdateClusterOutput
from ..server.server import Server


class ClusterApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClusterApiWithRawResponse(client, server, auth)

    def create_cluster(
        self,
        *,
        body: ClusterRequest | ClusterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateClusterOutput:
        """Creates a new Amazon DocumentDB elastic cluster and returns its cluster structure.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_cluster(body=body, request_options=request_options))

    def delete_cluster(
        self, cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteClusterOutput:
        """Delete an elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_cluster(cluster_arn, request_options=request_options))

    def get_cluster(self, cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetClusterOutput:
        """Returns information about a specific elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_cluster(cluster_arn, request_options=request_options))

    def list_clusters(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListClustersOutput:
        """Returns information about provisioned Amazon DocumentDB elastic clusters.

        Args:
            next_token: A pagination token provided by a previous request. If this parameter is specified, the response
                includes only records beyond this token, up to the value specified by max-results. If there is no more
                data in the responce, the nextToken will not be returned.
            max_results: The maximum number of elastic cluster snapshot results to receive in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_clusters(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_cluster(
        self,
        cluster_arn: str,
        *,
        body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateClusterOutput:
        """Modifies an elastic cluster. This includes updating admin-username/password, upgrading the API version, and
        setting up a backup window and maintenance window

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.update_cluster(cluster_arn, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ClusterApiWithRawResponse:
        return self._with_raw_response


class AsyncClusterApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClusterApiWithRawResponse(client, server, auth)

    async def create_cluster(
        self,
        *,
        body: ClusterRequest | ClusterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateClusterOutput:
        """Creates a new Amazon DocumentDB elastic cluster and returns its cluster structure.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_cluster(body=body, request_options=request_options))

    async def delete_cluster(
        self, cluster_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteClusterOutput:
        """Delete an elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_cluster(cluster_arn, request_options=request_options))

    async def get_cluster(
        self, cluster_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetClusterOutput:
        """Returns information about a specific elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_cluster(cluster_arn, request_options=request_options))

    async def list_clusters(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListClustersOutput:
        """Returns information about provisioned Amazon DocumentDB elastic clusters.

        Args:
            next_token: A pagination token provided by a previous request. If this parameter is specified, the response
                includes only records beyond this token, up to the value specified by max-results. If there is no more
                data in the responce, the nextToken will not be returned.
            max_results: The maximum number of elastic cluster snapshot results to receive in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_clusters(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_cluster(
        self,
        cluster_arn: str,
        *,
        body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateClusterOutput:
        """Modifies an elastic cluster. This includes updating admin-username/password, upgrading the API version, and
        setting up a backup window and maintenance window

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            body: The request body.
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
            await self._with_raw_response.update_cluster(cluster_arn, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncClusterApiWithRawResponse:
        return self._with_raw_response


class ClusterApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cluster(
        self,
        *,
        body: ClusterRequest | ClusterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateClusterOutput, CreateClusterErrorBody]:
        """Creates a new Amazon DocumentDB elastic cluster and returns its cluster structure.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api("/cluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterRequest | ClusterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateClusterOutput],
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )

    def delete_cluster(
        self, cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteClusterOutput, DeleteClusterErrorBody]:
        """Delete an elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster/{clusterArn}"
            ),
            path_params=[param[str]("clusterArn", cluster_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteClusterOutput],
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )

    def get_cluster(
        self, cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetClusterOutput, GetClusterErrorBody]:
        """Returns information about a specific elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster/{clusterArn}"
            ),
            path_params=[param[str]("clusterArn", cluster_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetClusterOutput],
            error_mapper=get_cluster_error_mapper,
            request_options=request_options,
        )

    def list_clusters(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClustersOutput, ListClustersErrorBody]:
        """Returns information about provisioned Amazon DocumentDB elastic clusters.

        Args:
            next_token: A pagination token provided by a previous request. If this parameter is specified, the response
                includes only records beyond this token, up to the value specified by max-results. If there is no more
                data in the responce, the nextToken will not be returned.
            max_results: The maximum number of elastic cluster snapshot results to receive in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api("/clusters"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListClustersOutput],
            error_mapper=list_clusters_error_mapper,
            request_options=request_options,
        )

    def update_cluster(
        self,
        cluster_arn: str,
        *,
        body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateClusterOutput, UpdateClusterErrorBody]:
        """Modifies an elastic cluster. This includes updating admin-username/password, upgrading the API version, and
        setting up a backup window and maintenance window

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster/{clusterArn}"
            ),
            path_params=[param[str]("clusterArn", cluster_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateClusterOutput],
            error_mapper=update_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncClusterApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cluster(
        self,
        *,
        body: ClusterRequest | ClusterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateClusterOutput, CreateClusterErrorBody]:
        """Creates a new Amazon DocumentDB elastic cluster and returns its cluster structure.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api("/cluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterRequest | ClusterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateClusterOutput],
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )

    async def delete_cluster(
        self, cluster_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteClusterOutput, DeleteClusterErrorBody]:
        """Delete an elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster that is to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster/{clusterArn}"
            ),
            path_params=[param[str]("clusterArn", cluster_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteClusterOutput],
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )

    async def get_cluster(
        self, cluster_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetClusterOutput, GetClusterErrorBody]:
        """Returns information about a specific elastic cluster.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster/{clusterArn}"
            ),
            path_params=[param[str]("clusterArn", cluster_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetClusterOutput],
            error_mapper=get_cluster_error_mapper,
            request_options=request_options,
        )

    async def list_clusters(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClustersOutput, ListClustersErrorBody]:
        """Returns information about provisioned Amazon DocumentDB elastic clusters.

        Args:
            next_token: A pagination token provided by a previous request. If this parameter is specified, the response
                includes only records beyond this token, up to the value specified by max-results. If there is no more
                data in the responce, the nextToken will not be returned.
            max_results: The maximum number of elastic cluster snapshot results to receive in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api("/clusters"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListClustersOutput],
            error_mapper=list_clusters_error_mapper,
            request_options=request_options,
        )

    async def update_cluster(
        self,
        cluster_arn: str,
        *,
        body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateClusterOutput, UpdateClusterErrorBody]:
        """Modifies an elastic cluster. This includes updating admin-username/password, upgrading the API version, and
        setting up a backup window and maintenance window

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster/{clusterArn}"
            ),
            path_params=[param[str]("clusterArn", cluster_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateClusterOutput],
            error_mapper=update_cluster_error_mapper,
            request_options=request_options,
        )
