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
from ..errors.create_db_cluster_error import CreateDbClusterErrorBody, create_db_cluster_error_mapper
from ..errors.create_db_instance_error import CreateDbInstanceErrorBody, create_db_instance_error_mapper
from ..errors.delete_db_cluster_error import DeleteDbClusterErrorBody, delete_db_cluster_error_mapper
from ..errors.describe_db_clusters_error import DescribeDbClustersErrorBody, describe_db_clusters_error_mapper
from ..errors.describe_db_instances_error import DescribeDbInstancesErrorBody, describe_db_instances_error_mapper
from ..models.action_create_db_cluster_request import ActionCreateDbClusterRequest, ActionCreateDbClusterRequestDict
from ..models.action_create_db_instance_request import ActionCreateDbInstanceRequest, ActionCreateDbInstanceRequestDict
from ..models.action_delete_db_cluster_request import ActionDeleteDbClusterRequest, ActionDeleteDbClusterRequestDict
from ..models.action_describe_db_clusters_request import (
    ActionDescribeDbClustersRequest,
    ActionDescribeDbClustersRequestDict,
)
from ..models.action_describe_db_instances_request import (
    ActionDescribeDbInstancesRequest,
    ActionDescribeDbInstancesRequestDict,
)
from ..server.server import Server


class AmazonDocumentdbApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AmazonDocumentdbApiWithRawResponse(client, server, auth)

    def create_db_cluster(
        self,
        body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new Amazon DocumentDB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterAlreadyExistsFault; DBSubnetGroupDoesNotCoverEnoughAZs;
                InsufficientStorageClusterCapacityFault; InvalidDBClusterStateFault; InvalidDBInstanceStateFault;
                InvalidDBSubnetGroupStateFault; InvalidGlobalClusterStateFault; InvalidSubnet;
                InvalidVPCNetworkStateFault; KMSKeyNotAccessibleFault; NetworkTypeNotSupported;
                StorageQuotaExceededFault DBClusterNotFoundFault; DBClusterParameterGroupNotFoundFault;
                DBInstanceNotFoundFault; DBSubnetGroupNotFoundFault; GlobalClusterNotFoundFault
                DBClusterQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_db_cluster(body, request_options=request_options))

    def create_db_instance(
        self,
        body: ActionCreateDbInstanceRequest | ActionCreateDbInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthorizationNotFoundFault; DBClusterNotFoundFault; DBParameterGroupNotFoundFault;
                DBSecurityGroupNotFoundFault; DBSubnetGroupNotFoundFault DBInstanceAlreadyExistsFault;
                DBSubnetGroupDoesNotCoverEnoughAZs; InstanceQuotaExceededFault; InsufficientDBInstanceCapacityFault;
                InvalidDBClusterStateFault; InvalidSubnet; InvalidVPCNetworkStateFault; KMSKeyNotAccessibleFault;
                StorageQuotaExceededFault; StorageTypeNotSupportedFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_db_instance(body, request_options=request_options))

    def delete_db_cluster(
        self,
        body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a previously provisioned cluster. When you delete a cluster, all automated backups for that cluster
        are deleted and can't be recovered. Manual DB cluster snapshots of the specified cluster are not deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault DBClusterSnapshotAlreadyExistsFault; InvalidDBClusterSnapshotStateFault;
                InvalidDBClusterStateFault; SnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_db_cluster(body, request_options=request_options))

    def describe_db_clusters(
        self,
        body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about provisioned Amazon DocumentDB clusters. This API operation supports pagination. For
        certain management features such as cluster and instance lifecycle management, Amazon DocumentDB leverages
        operational technology that is shared with Amazon RDS and Amazon Neptune. Use the filterName=engine,Values=docdb
        filter parameter to return only Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_clusters(body, request_options=request_options))

    def describe_db_instances(
        self,
        body: ActionDescribeDbInstancesRequest | ActionDescribeDbInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about provisioned Amazon DocumentDB instances. This API supports pagination.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBInstanceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_instances(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AmazonDocumentdbApiWithRawResponse:
        return self._with_raw_response


class AsyncAmazonDocumentdbApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAmazonDocumentdbApiWithRawResponse(client, server, auth)

    async def create_db_cluster(
        self,
        body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new Amazon DocumentDB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterAlreadyExistsFault; DBSubnetGroupDoesNotCoverEnoughAZs;
                InsufficientStorageClusterCapacityFault; InvalidDBClusterStateFault; InvalidDBInstanceStateFault;
                InvalidDBSubnetGroupStateFault; InvalidGlobalClusterStateFault; InvalidSubnet;
                InvalidVPCNetworkStateFault; KMSKeyNotAccessibleFault; NetworkTypeNotSupported;
                StorageQuotaExceededFault DBClusterNotFoundFault; DBClusterParameterGroupNotFoundFault;
                DBInstanceNotFoundFault; DBSubnetGroupNotFoundFault; GlobalClusterNotFoundFault
                DBClusterQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_db_cluster(body, request_options=request_options))

    async def create_db_instance(
        self,
        body: ActionCreateDbInstanceRequest | ActionCreateDbInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthorizationNotFoundFault; DBClusterNotFoundFault; DBParameterGroupNotFoundFault;
                DBSecurityGroupNotFoundFault; DBSubnetGroupNotFoundFault DBInstanceAlreadyExistsFault;
                DBSubnetGroupDoesNotCoverEnoughAZs; InstanceQuotaExceededFault; InsufficientDBInstanceCapacityFault;
                InvalidDBClusterStateFault; InvalidSubnet; InvalidVPCNetworkStateFault; KMSKeyNotAccessibleFault;
                StorageQuotaExceededFault; StorageTypeNotSupportedFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_db_instance(body, request_options=request_options))

    async def delete_db_cluster(
        self,
        body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a previously provisioned cluster. When you delete a cluster, all automated backups for that cluster
        are deleted and can't be recovered. Manual DB cluster snapshots of the specified cluster are not deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault DBClusterSnapshotAlreadyExistsFault; InvalidDBClusterSnapshotStateFault;
                InvalidDBClusterStateFault; SnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_db_cluster(body, request_options=request_options))

    async def describe_db_clusters(
        self,
        body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about provisioned Amazon DocumentDB clusters. This API operation supports pagination. For
        certain management features such as cluster and instance lifecycle management, Amazon DocumentDB leverages
        operational technology that is shared with Amazon RDS and Amazon Neptune. Use the filterName=engine,Values=docdb
        filter parameter to return only Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_db_clusters(body, request_options=request_options))

    async def describe_db_instances(
        self,
        body: ActionDescribeDbInstancesRequest | ActionDescribeDbInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about provisioned Amazon DocumentDB instances. This API supports pagination.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBInstanceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_db_instances(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAmazonDocumentdbApiWithRawResponse:
        return self._with_raw_response


class AmazonDocumentdbApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_cluster(
        self,
        body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbClusterErrorBody]:
        """Creates a new Amazon DocumentDB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_db_cluster_error_mapper,
            request_options=request_options,
        )

    def create_db_instance(
        self,
        body: ActionCreateDbInstanceRequest | ActionCreateDbInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbInstanceErrorBody]:
        """Creates a new instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateDbInstanceRequest | ActionCreateDbInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_db_instance_error_mapper,
            request_options=request_options,
        )

    def delete_db_cluster(
        self,
        body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbClusterErrorBody]:
        """Deletes a previously provisioned cluster. When you delete a cluster, all automated backups for that cluster
        are deleted and can't be recovered. Manual DB cluster snapshots of the specified cluster are not deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_db_cluster_error_mapper,
            request_options=request_options,
        )

    def describe_db_clusters(
        self,
        body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClustersErrorBody]:
        """Returns information about provisioned Amazon DocumentDB clusters. This API operation supports pagination. For
        certain management features such as cluster and instance lifecycle management, Amazon DocumentDB leverages
        operational technology that is shared with Amazon RDS and Amazon Neptune. Use the filterName=engine,Values=docdb
        filter parameter to return only Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_clusters_error_mapper,
            request_options=request_options,
        )

    def describe_db_instances(
        self,
        body: ActionDescribeDbInstancesRequest | ActionDescribeDbInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbInstancesErrorBody]:
        """Returns information about provisioned Amazon DocumentDB instances. This API supports pagination.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbInstancesRequest | ActionDescribeDbInstancesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_instances_error_mapper,
            request_options=request_options,
        )


class AsyncAmazonDocumentdbApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_cluster(
        self,
        body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbClusterErrorBody]:
        """Creates a new Amazon DocumentDB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_db_cluster_error_mapper,
            request_options=request_options,
        )

    async def create_db_instance(
        self,
        body: ActionCreateDbInstanceRequest | ActionCreateDbInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbInstanceErrorBody]:
        """Creates a new instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateDbInstanceRequest | ActionCreateDbInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_db_instance_error_mapper,
            request_options=request_options,
        )

    async def delete_db_cluster(
        self,
        body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbClusterErrorBody]:
        """Deletes a previously provisioned cluster. When you delete a cluster, all automated backups for that cluster
        are deleted and can't be recovered. Manual DB cluster snapshots of the specified cluster are not deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_db_cluster_error_mapper,
            request_options=request_options,
        )

    async def describe_db_clusters(
        self,
        body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClustersErrorBody]:
        """Returns information about provisioned Amazon DocumentDB clusters. This API operation supports pagination. For
        certain management features such as cluster and instance lifecycle management, Amazon DocumentDB leverages
        operational technology that is shared with Amazon RDS and Amazon Neptune. Use the filterName=engine,Values=docdb
        filter parameter to return only Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_clusters_error_mapper,
            request_options=request_options,
        )

    async def describe_db_instances(
        self,
        body: ActionDescribeDbInstancesRequest | ActionDescribeDbInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbInstancesErrorBody]:
        """Returns information about provisioned Amazon DocumentDB instances. This API supports pagination.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbInstancesRequest | ActionDescribeDbInstancesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_instances_error_mapper,
            request_options=request_options,
        )
