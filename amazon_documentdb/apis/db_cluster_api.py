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
from ..errors.create_db_cluster2_error import CreateDbCluster2ErrorBody, create_db_cluster2_error_mapper
from ..errors.delete_db_cluster2_error import DeleteDbCluster2ErrorBody, delete_db_cluster2_error_mapper
from ..errors.describe_db_clusters2_error import DescribeDbClusters2ErrorBody, describe_db_clusters2_error_mapper
from ..errors.modify_db_cluster_error import ModifyDbClusterErrorBody, modify_db_cluster_error_mapper
from ..errors.restore_db_cluster_from_snapshot_error import (
    RestoreDbClusterFromSnapshotErrorBody,
    restore_db_cluster_from_snapshot_error_mapper,
)
from ..errors.restore_db_cluster_to_point_in_time_error import (
    RestoreDbClusterToPointInTimeErrorBody,
    restore_db_cluster_to_point_in_time_error_mapper,
)
from ..errors.start_db_cluster_error import StartDbClusterErrorBody, start_db_cluster_error_mapper
from ..errors.stop_db_cluster_error import StopDbClusterErrorBody, stop_db_cluster_error_mapper
from ..models.action_create_db_cluster_request import ActionCreateDbClusterRequest, ActionCreateDbClusterRequestDict
from ..models.action_delete_db_cluster_request import ActionDeleteDbClusterRequest, ActionDeleteDbClusterRequestDict
from ..models.action_describe_db_clusters_request import (
    ActionDescribeDbClustersRequest,
    ActionDescribeDbClustersRequestDict,
)
from ..models.action_modify_db_cluster_request import ActionModifyDbClusterRequest, ActionModifyDbClusterRequestDict
from ..models.action_restore_db_cluster_from_snapshot_request import (
    ActionRestoreDbClusterFromSnapshotRequest,
    ActionRestoreDbClusterFromSnapshotRequestDict,
)
from ..models.action_restore_db_cluster_to_point_in_time_request import (
    ActionRestoreDbClusterToPointInTimeRequest,
    ActionRestoreDbClusterToPointInTimeRequestDict,
)
from ..models.action_start_db_cluster_request import ActionStartDbClusterRequest, ActionStartDbClusterRequestDict
from ..models.action_stop_db_cluster_request import ActionStopDbClusterRequest, ActionStopDbClusterRequestDict
from ..server.server import Server


class DbClusterApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DbClusterApiWithRawResponse(client, server, auth)

    def create_db_cluster2(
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
        return unwrap(self._with_raw_response.create_db_cluster2(body, request_options=request_options))

    def delete_db_cluster2(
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
        return unwrap(self._with_raw_response.delete_db_cluster2(body, request_options=request_options))

    def describe_db_clusters2(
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
        return unwrap(self._with_raw_response.describe_db_clusters2(body, request_options=request_options))

    def modify_db_cluster(
        self,
        body: ActionModifyDbClusterRequest | ActionModifyDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a setting for an Amazon DocumentDB cluster. You can change one or more database configuration
        parameters by specifying these parameters and the new values in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterAlreadyExistsFault; InvalidDBClusterStateFault; InvalidDBInstanceStateFault;
                InvalidDBSecurityGroupStateFault; InvalidDBSubnetGroupStateFault; InvalidSubnet;
                InvalidVPCNetworkStateFault; NetworkTypeNotSupported; StorageQuotaExceededFault DBClusterNotFoundFault;
                DBClusterParameterGroupNotFoundFault; DBSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_db_cluster(body, request_options=request_options))

    def restore_db_cluster_from_snapshot(
        self,
        body: ActionRestoreDbClusterFromSnapshotRequest | ActionRestoreDbClusterFromSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new cluster from a snapshot or cluster snapshot. If a snapshot is specified, the target cluster is
        created from the source DB snapshot with a default configuration and default security group. If a cluster
        snapshot is specified, the target cluster is created from the source cluster restore point with the same
        configuration as the original source DB cluster, except that the new cluster is created with the default
        security group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterAlreadyExistsFault; InsufficientStorageClusterCapacityFault;
                InvalidDBClusterSnapshotStateFault; InvalidDBSnapshotStateFault; InvalidRestoreFault; InvalidSubnet;
                InvalidVPCNetworkStateFault; KMSKeyNotAccessibleFault; NetworkTypeNotSupported;
                StorageQuotaExceededFault DBClusterQuotaExceededFault; InsufficientDBClusterCapacityFault
                DBClusterSnapshotNotFoundFault; DBSnapshotNotFoundFault; DBSubnetGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.restore_db_cluster_from_snapshot(body, request_options=request_options))

    def restore_db_cluster_to_point_in_time(
        self,
        body: ActionRestoreDbClusterToPointInTimeRequest | ActionRestoreDbClusterToPointInTimeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Restores a cluster to an arbitrary point in time. Users can restore to any point in time before
        LatestRestorableTime for up to BackupRetentionPeriod days. The target cluster is created from the source cluster
        with the same configuration as the original cluster, except that the new cluster is created with the default
        security group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterAlreadyExistsFault; InsufficientStorageClusterCapacityFault;
                InvalidDBClusterSnapshotStateFault; InvalidDBClusterStateFault; InvalidDBSnapshotStateFault;
                InvalidRestoreFault; InvalidSubnet; InvalidVPCNetworkStateFault; KMSKeyNotAccessibleFault;
                NetworkTypeNotSupported; StorageQuotaExceededFault DBClusterNotFoundFault;
                DBClusterSnapshotNotFoundFault; DBSubnetGroupNotFoundFault DBClusterQuotaExceededFault;
                InsufficientDBClusterCapacityFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.restore_db_cluster_to_point_in_time(body, request_options=request_options)
        )

    def start_db_cluster(
        self,
        body: ActionStartDbClusterRequest | ActionStartDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Restarts the stopped cluster that is specified by DBClusterIdentifier. For more information, see Stopping and
        Starting an Amazon DocumentDB Cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault InvalidDBClusterStateFault; InvalidDBInstanceStateFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.start_db_cluster(body, request_options=request_options))

    def stop_db_cluster(
        self,
        body: ActionStopDbClusterRequest | ActionStopDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Stops the running cluster that is specified by DBClusterIdentifier. The cluster must be in the available
        state. For more information, see Stopping and Starting an Amazon DocumentDB Cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault InvalidDBClusterStateFault; InvalidDBInstanceStateFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.stop_db_cluster(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DbClusterApiWithRawResponse:
        return self._with_raw_response


class AsyncDbClusterApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDbClusterApiWithRawResponse(client, server, auth)

    async def create_db_cluster2(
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
        return unwrap(await self._with_raw_response.create_db_cluster2(body, request_options=request_options))

    async def delete_db_cluster2(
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
        return unwrap(await self._with_raw_response.delete_db_cluster2(body, request_options=request_options))

    async def describe_db_clusters2(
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
        return unwrap(await self._with_raw_response.describe_db_clusters2(body, request_options=request_options))

    async def modify_db_cluster(
        self,
        body: ActionModifyDbClusterRequest | ActionModifyDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a setting for an Amazon DocumentDB cluster. You can change one or more database configuration
        parameters by specifying these parameters and the new values in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterAlreadyExistsFault; InvalidDBClusterStateFault; InvalidDBInstanceStateFault;
                InvalidDBSecurityGroupStateFault; InvalidDBSubnetGroupStateFault; InvalidSubnet;
                InvalidVPCNetworkStateFault; NetworkTypeNotSupported; StorageQuotaExceededFault DBClusterNotFoundFault;
                DBClusterParameterGroupNotFoundFault; DBSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_db_cluster(body, request_options=request_options))

    async def restore_db_cluster_from_snapshot(
        self,
        body: ActionRestoreDbClusterFromSnapshotRequest | ActionRestoreDbClusterFromSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new cluster from a snapshot or cluster snapshot. If a snapshot is specified, the target cluster is
        created from the source DB snapshot with a default configuration and default security group. If a cluster
        snapshot is specified, the target cluster is created from the source cluster restore point with the same
        configuration as the original source DB cluster, except that the new cluster is created with the default
        security group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterAlreadyExistsFault; InsufficientStorageClusterCapacityFault;
                InvalidDBClusterSnapshotStateFault; InvalidDBSnapshotStateFault; InvalidRestoreFault; InvalidSubnet;
                InvalidVPCNetworkStateFault; KMSKeyNotAccessibleFault; NetworkTypeNotSupported;
                StorageQuotaExceededFault DBClusterQuotaExceededFault; InsufficientDBClusterCapacityFault
                DBClusterSnapshotNotFoundFault; DBSnapshotNotFoundFault; DBSubnetGroupNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.restore_db_cluster_from_snapshot(body, request_options=request_options)
        )

    async def restore_db_cluster_to_point_in_time(
        self,
        body: ActionRestoreDbClusterToPointInTimeRequest | ActionRestoreDbClusterToPointInTimeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Restores a cluster to an arbitrary point in time. Users can restore to any point in time before
        LatestRestorableTime for up to BackupRetentionPeriod days. The target cluster is created from the source cluster
        with the same configuration as the original cluster, except that the new cluster is created with the default
        security group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterAlreadyExistsFault; InsufficientStorageClusterCapacityFault;
                InvalidDBClusterSnapshotStateFault; InvalidDBClusterStateFault; InvalidDBSnapshotStateFault;
                InvalidRestoreFault; InvalidSubnet; InvalidVPCNetworkStateFault; KMSKeyNotAccessibleFault;
                NetworkTypeNotSupported; StorageQuotaExceededFault DBClusterNotFoundFault;
                DBClusterSnapshotNotFoundFault; DBSubnetGroupNotFoundFault DBClusterQuotaExceededFault;
                InsufficientDBClusterCapacityFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.restore_db_cluster_to_point_in_time(body, request_options=request_options)
        )

    async def start_db_cluster(
        self,
        body: ActionStartDbClusterRequest | ActionStartDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Restarts the stopped cluster that is specified by DBClusterIdentifier. For more information, see Stopping and
        Starting an Amazon DocumentDB Cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault InvalidDBClusterStateFault; InvalidDBInstanceStateFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.start_db_cluster(body, request_options=request_options))

    async def stop_db_cluster(
        self,
        body: ActionStopDbClusterRequest | ActionStopDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops the running cluster that is specified by DBClusterIdentifier. The cluster must be in the available
        state. For more information, see Stopping and Starting an Amazon DocumentDB Cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault InvalidDBClusterStateFault; InvalidDBInstanceStateFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.stop_db_cluster(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDbClusterApiWithRawResponse:
        return self._with_raw_response


class DbClusterApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_cluster2(
        self,
        body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbCluster2ErrorBody]:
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
            error_mapper=create_db_cluster2_error_mapper,
            request_options=request_options,
        )

    def delete_db_cluster2(
        self,
        body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbCluster2ErrorBody]:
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
            error_mapper=delete_db_cluster2_error_mapper,
            request_options=request_options,
        )

    def describe_db_clusters2(
        self,
        body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusters2ErrorBody]:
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
            error_mapper=describe_db_clusters2_error_mapper,
            request_options=request_options,
        )

    def modify_db_cluster(
        self,
        body: ActionModifyDbClusterRequest | ActionModifyDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbClusterErrorBody]:
        """Modifies a setting for an Amazon DocumentDB cluster. You can change one or more database configuration
        parameters by specifying these parameters and the new values in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyDbClusterRequest | ActionModifyDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_db_cluster_error_mapper,
            request_options=request_options,
        )

    def restore_db_cluster_from_snapshot(
        self,
        body: ActionRestoreDbClusterFromSnapshotRequest | ActionRestoreDbClusterFromSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreDbClusterFromSnapshotErrorBody]:
        """Creates a new cluster from a snapshot or cluster snapshot. If a snapshot is specified, the target cluster is
        created from the source DB snapshot with a default configuration and default security group. If a cluster
        snapshot is specified, the target cluster is created from the source cluster restore point with the same
        configuration as the original source DB cluster, except that the new cluster is created with the default
        security group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreDBClusterFromSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRestoreDbClusterFromSnapshotRequest | ActionRestoreDbClusterFromSnapshotRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=restore_db_cluster_from_snapshot_error_mapper,
            request_options=request_options,
        )

    def restore_db_cluster_to_point_in_time(
        self,
        body: ActionRestoreDbClusterToPointInTimeRequest | ActionRestoreDbClusterToPointInTimeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreDbClusterToPointInTimeErrorBody]:
        """Restores a cluster to an arbitrary point in time. Users can restore to any point in time before
        LatestRestorableTime for up to BackupRetentionPeriod days. The target cluster is created from the source cluster
        with the same configuration as the original cluster, except that the new cluster is created with the default
        security group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreDBClusterToPointInTime"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRestoreDbClusterToPointInTimeRequest | ActionRestoreDbClusterToPointInTimeRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=restore_db_cluster_to_point_in_time_error_mapper,
            request_options=request_options,
        )

    def start_db_cluster(
        self,
        body: ActionStartDbClusterRequest | ActionStartDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartDbClusterErrorBody]:
        """Restarts the stopped cluster that is specified by DBClusterIdentifier. For more information, see Stopping and
        Starting an Amazon DocumentDB Cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStartDbClusterRequest | ActionStartDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_db_cluster_error_mapper,
            request_options=request_options,
        )

    def stop_db_cluster(
        self,
        body: ActionStopDbClusterRequest | ActionStopDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopDbClusterErrorBody]:
        """Stops the running cluster that is specified by DBClusterIdentifier. The cluster must be in the available
        state. For more information, see Stopping and Starting an Amazon DocumentDB Cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StopDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStopDbClusterRequest | ActionStopDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_db_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncDbClusterApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_cluster2(
        self,
        body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbCluster2ErrorBody]:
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
            error_mapper=create_db_cluster2_error_mapper,
            request_options=request_options,
        )

    async def delete_db_cluster2(
        self,
        body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbCluster2ErrorBody]:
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
            error_mapper=delete_db_cluster2_error_mapper,
            request_options=request_options,
        )

    async def describe_db_clusters2(
        self,
        body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusters2ErrorBody]:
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
            error_mapper=describe_db_clusters2_error_mapper,
            request_options=request_options,
        )

    async def modify_db_cluster(
        self,
        body: ActionModifyDbClusterRequest | ActionModifyDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbClusterErrorBody]:
        """Modifies a setting for an Amazon DocumentDB cluster. You can change one or more database configuration
        parameters by specifying these parameters and the new values in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyDbClusterRequest | ActionModifyDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_db_cluster_error_mapper,
            request_options=request_options,
        )

    async def restore_db_cluster_from_snapshot(
        self,
        body: ActionRestoreDbClusterFromSnapshotRequest | ActionRestoreDbClusterFromSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreDbClusterFromSnapshotErrorBody]:
        """Creates a new cluster from a snapshot or cluster snapshot. If a snapshot is specified, the target cluster is
        created from the source DB snapshot with a default configuration and default security group. If a cluster
        snapshot is specified, the target cluster is created from the source cluster restore point with the same
        configuration as the original source DB cluster, except that the new cluster is created with the default
        security group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreDBClusterFromSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRestoreDbClusterFromSnapshotRequest | ActionRestoreDbClusterFromSnapshotRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=restore_db_cluster_from_snapshot_error_mapper,
            request_options=request_options,
        )

    async def restore_db_cluster_to_point_in_time(
        self,
        body: ActionRestoreDbClusterToPointInTimeRequest | ActionRestoreDbClusterToPointInTimeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RestoreDbClusterToPointInTimeErrorBody]:
        """Restores a cluster to an arbitrary point in time. Users can restore to any point in time before
        LatestRestorableTime for up to BackupRetentionPeriod days. The target cluster is created from the source cluster
        with the same configuration as the original cluster, except that the new cluster is created with the default
        security group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreDBClusterToPointInTime"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRestoreDbClusterToPointInTimeRequest | ActionRestoreDbClusterToPointInTimeRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=restore_db_cluster_to_point_in_time_error_mapper,
            request_options=request_options,
        )

    async def start_db_cluster(
        self,
        body: ActionStartDbClusterRequest | ActionStartDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartDbClusterErrorBody]:
        """Restarts the stopped cluster that is specified by DBClusterIdentifier. For more information, see Stopping and
        Starting an Amazon DocumentDB Cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStartDbClusterRequest | ActionStartDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_db_cluster_error_mapper,
            request_options=request_options,
        )

    async def stop_db_cluster(
        self,
        body: ActionStopDbClusterRequest | ActionStopDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopDbClusterErrorBody]:
        """Stops the running cluster that is specified by DBClusterIdentifier. The cluster must be in the available
        state. For more information, see Stopping and Starting an Amazon DocumentDB Cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StopDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStopDbClusterRequest | ActionStopDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_db_cluster_error_mapper,
            request_options=request_options,
        )
