from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    form_body,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.add_source_identifier_to_subscription_error import (
    AddSourceIdentifierToSubscriptionErrorBody,
    add_source_identifier_to_subscription_error_mapper,
)
from ..errors.apply_pending_maintenance_action1_error import (
    ApplyPendingMaintenanceAction1ErrorBody,
    apply_pending_maintenance_action1_error_mapper,
)
from ..errors.apply_pending_maintenance_action_error import (
    ApplyPendingMaintenanceActionErrorBody,
    apply_pending_maintenance_action_error_mapper,
)
from ..errors.copy_cluster_snapshot_error import CopyClusterSnapshotErrorBody, copy_cluster_snapshot_error_mapper
from ..errors.copy_db_cluster_parameter_group_error import (
    CopyDbClusterParameterGroupErrorBody,
    copy_db_cluster_parameter_group_error_mapper,
)
from ..errors.copy_db_cluster_snapshot_error import (
    CopyDbClusterSnapshotErrorBody,
    copy_db_cluster_snapshot_error_mapper,
)
from ..errors.delete_db_instance_error import DeleteDbInstanceErrorBody, delete_db_instance_error_mapper
from ..errors.describe_certificates_error import DescribeCertificatesErrorBody, describe_certificates_error_mapper
from ..errors.describe_db_cluster_parameters_error import (
    DescribeDbClusterParametersErrorBody,
    describe_db_cluster_parameters_error_mapper,
)
from ..errors.describe_db_cluster_snapshot_attributes_error import (
    DescribeDbClusterSnapshotAttributesErrorBody,
    describe_db_cluster_snapshot_attributes_error_mapper,
)
from ..errors.describe_pending_maintenance_actions_error import (
    DescribePendingMaintenanceActionsErrorBody,
    describe_pending_maintenance_actions_error_mapper,
)
from ..errors.failover_db_cluster_error import FailoverDbClusterErrorBody, failover_db_cluster_error_mapper
from ..errors.failover_global_cluster_error import FailoverGlobalClusterErrorBody, failover_global_cluster_error_mapper
from ..errors.get_pending_maintenance_action_error import (
    GetPendingMaintenanceActionErrorBody,
    get_pending_maintenance_action_error_mapper,
)
from ..errors.list_cluster_snapshots2_error import ListClusterSnapshots2ErrorBody, list_cluster_snapshots2_error_mapper
from ..errors.list_clusters2_error import ListClusters2ErrorBody, list_clusters2_error_mapper
from ..errors.list_pending_maintenance_actions_error import (
    ListPendingMaintenanceActionsErrorBody,
    list_pending_maintenance_actions_error_mapper,
)
from ..errors.modify_db_cluster_snapshot_attribute_error import (
    ModifyDbClusterSnapshotAttributeErrorBody,
    modify_db_cluster_snapshot_attribute_error_mapper,
)
from ..errors.modify_db_instance_error import ModifyDbInstanceErrorBody, modify_db_instance_error_mapper
from ..errors.reboot_db_instance_error import RebootDbInstanceErrorBody, reboot_db_instance_error_mapper
from ..errors.remove_from_global_cluster_error import (
    RemoveFromGlobalClusterErrorBody,
    remove_from_global_cluster_error_mapper,
)
from ..errors.remove_source_identifier_from_subscription_error import (
    RemoveSourceIdentifierFromSubscriptionErrorBody,
    remove_source_identifier_from_subscription_error_mapper,
)
from ..errors.restore_cluster_from_snapshot_error import (
    RestoreClusterFromSnapshotErrorBody,
    restore_cluster_from_snapshot_error_mapper,
)
from ..errors.start_cluster_error import StartClusterErrorBody, start_cluster_error_mapper
from ..errors.stop_cluster_error import StopClusterErrorBody, stop_cluster_error_mapper
from ..errors.switchover_global_cluster_error import (
    SwitchoverGlobalClusterErrorBody,
    switchover_global_cluster_error_mapper,
)
from ..models.action_add_source_identifier_to_subscription_request import (
    ActionAddSourceIdentifierToSubscriptionRequest,
    ActionAddSourceIdentifierToSubscriptionRequestDict,
)
from ..models.action_apply_pending_maintenance_action_request import (
    ActionApplyPendingMaintenanceActionRequest,
    ActionApplyPendingMaintenanceActionRequestDict,
)
from ..models.action_copy_db_cluster_parameter_group_request import (
    ActionCopyDbClusterParameterGroupRequest,
    ActionCopyDbClusterParameterGroupRequestDict,
)
from ..models.action_copy_db_cluster_snapshot_request import (
    ActionCopyDbClusterSnapshotRequest,
    ActionCopyDbClusterSnapshotRequestDict,
)
from ..models.action_delete_db_instance_request import ActionDeleteDbInstanceRequest, ActionDeleteDbInstanceRequestDict
from ..models.action_describe_certificates_request import (
    ActionDescribeCertificatesRequest,
    ActionDescribeCertificatesRequestDict,
)
from ..models.action_describe_db_cluster_parameters_request import (
    ActionDescribeDbClusterParametersRequest,
    ActionDescribeDbClusterParametersRequestDict,
)
from ..models.action_describe_db_cluster_snapshot_attributes_request import (
    ActionDescribeDbClusterSnapshotAttributesRequest,
    ActionDescribeDbClusterSnapshotAttributesRequestDict,
)
from ..models.action_describe_db_engine_versions_request import (
    ActionDescribeDbEngineVersionsRequest,
    ActionDescribeDbEngineVersionsRequestDict,
)
from ..models.action_describe_engine_default_cluster_parameters_request import (
    ActionDescribeEngineDefaultClusterParametersRequest,
    ActionDescribeEngineDefaultClusterParametersRequestDict,
)
from ..models.action_describe_event_categories_request import (
    ActionDescribeEventCategoriesRequest,
    ActionDescribeEventCategoriesRequestDict,
)
from ..models.action_describe_events_request import ActionDescribeEventsRequest, ActionDescribeEventsRequestDict
from ..models.action_describe_orderable_db_instance_options_request import (
    ActionDescribeOrderableDbInstanceOptionsRequest,
    ActionDescribeOrderableDbInstanceOptionsRequestDict,
)
from ..models.action_describe_pending_maintenance_actions_request import (
    ActionDescribePendingMaintenanceActionsRequest,
    ActionDescribePendingMaintenanceActionsRequestDict,
)
from ..models.action_describe_serverless_v2_platform_versions_request import (
    ActionDescribeServerlessV2PlatformVersionsRequest,
    ActionDescribeServerlessV2PlatformVersionsRequestDict,
)
from ..models.action_failover_db_cluster_request import (
    ActionFailoverDbClusterRequest,
    ActionFailoverDbClusterRequestDict,
)
from ..models.action_failover_global_cluster_request import (
    ActionFailoverGlobalClusterRequest,
    ActionFailoverGlobalClusterRequestDict,
)
from ..models.action_modify_db_cluster_snapshot_attribute_request import (
    ActionModifyDbClusterSnapshotAttributeRequest,
    ActionModifyDbClusterSnapshotAttributeRequestDict,
)
from ..models.action_modify_db_instance_request import ActionModifyDbInstanceRequest, ActionModifyDbInstanceRequestDict
from ..models.action_reboot_db_instance_request import ActionRebootDbInstanceRequest, ActionRebootDbInstanceRequestDict
from ..models.action_remove_from_global_cluster_request import (
    ActionRemoveFromGlobalClusterRequest,
    ActionRemoveFromGlobalClusterRequestDict,
)
from ..models.action_remove_source_identifier_from_subscription_request import (
    ActionRemoveSourceIdentifierFromSubscriptionRequest,
    ActionRemoveSourceIdentifierFromSubscriptionRequestDict,
)
from ..models.action_switchover_global_cluster_request import (
    ActionSwitchoverGlobalClusterRequest,
    ActionSwitchoverGlobalClusterRequestDict,
)
from ..models.apply_pending_maintenance_action_output import ApplyPendingMaintenanceActionOutput
from ..models.cluster_snapshot_copy_request import ClusterSnapshotCopyRequest, ClusterSnapshotCopyRequestDict
from ..models.cluster_snapshot_restore_request import ClusterSnapshotRestoreRequest, ClusterSnapshotRestoreRequestDict
from ..models.copy_cluster_snapshot_output import CopyClusterSnapshotOutput
from ..models.get_pending_maintenance_action_output import GetPendingMaintenanceActionOutput
from ..models.list_cluster_snapshots_output import ListClusterSnapshotsOutput
from ..models.list_clusters_output import ListClustersOutput
from ..models.list_pending_maintenance_actions_output import ListPendingMaintenanceActionsOutput
from ..models.pending_action_request import PendingActionRequest, PendingActionRequestDict
from ..models.restore_cluster_from_snapshot_output import RestoreClusterFromSnapshotOutput
from ..models.start_cluster_output import StartClusterOutput
from ..models.stop_cluster_output import StopClusterOutput
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def add_source_identifier_to_subscription(
        self,
        body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a source identifier to an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SourceNotFoundFault; SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.add_source_identifier_to_subscription(body, request_options=request_options)
        )

    def apply_pending_maintenance_action(
        self,
        body: ActionApplyPendingMaintenanceActionRequest | ActionApplyPendingMaintenanceActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Applies a pending maintenance action to a resource (for example, to an Amazon DocumentDB instance).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidDBClusterStateFault; InvalidDBInstanceStateFault ResourceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.apply_pending_maintenance_action(body, request_options=request_options))

    def apply_pending_maintenance_action1(
        self,
        *,
        body: PendingActionRequest | PendingActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApplyPendingMaintenanceActionOutput:
        """The type of pending maintenance action to be applied to the resource.

        Args:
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
            self._with_raw_response.apply_pending_maintenance_action1(body=body, request_options=request_options)
        )

    def copy_cluster_snapshot(
        self,
        snapshot_arn: str,
        *,
        body: ClusterSnapshotCopyRequest | ClusterSnapshotCopyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CopyClusterSnapshotOutput:
        """Copies a snapshot of an elastic cluster.

        Args:
            snapshot_arn: The Amazon Resource Name (ARN) identifier of the elastic cluster snapshot.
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
        return unwrap(
            self._with_raw_response.copy_cluster_snapshot(snapshot_arn, body=body, request_options=request_options)
        )

    def copy_db_cluster_parameter_group(
        self,
        body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Copies the specified cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupAlreadyExistsFault; DBParameterGroupQuotaExceededFault
                DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.copy_db_cluster_parameter_group(body, request_options=request_options))

    def copy_db_cluster_snapshot(
        self,
        body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Copies a snapshot of a cluster. To copy a cluster snapshot from a shared manual cluster snapshot,
        SourceDBClusterSnapshotIdentifier must be the Amazon Resource Name (ARN) of the shared cluster snapshot. You can
        only copy a shared DB cluster snapshot, whether encrypted or not, in the same Amazon Web Services Region. To
        cancel the copy operation after it is in progress, delete the target cluster snapshot identified by
        TargetDBClusterSnapshotIdentifier while that cluster snapshot is in the copying status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotAlreadyExistsFault; InvalidDBClusterSnapshotStateFault;
                InvalidDBClusterStateFault; KMSKeyNotAccessibleFault; SnapshotQuotaExceededFault
                DBClusterSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.copy_db_cluster_snapshot(body, request_options=request_options))

    def delete_db_instance(
        self,
        body: ActionDeleteDbInstanceRequest | ActionDeleteDbInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a previously provisioned instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBInstanceNotFoundFault DBSnapshotAlreadyExistsFault; InvalidDBClusterStateFault;
                InvalidDBInstanceStateFault; SnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_db_instance(body, request_options=request_options))

    def describe_certificates(
        self,
        body: ActionDescribeCertificatesRequest | ActionDescribeCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of certificate authority (CA) certificates provided by Amazon DocumentDB for this Amazon Web
        Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_certificates(body, request_options=request_options))

    def describe_db_cluster_parameters(
        self,
        body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the detailed parameter list for a particular cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_cluster_parameters(body, request_options=request_options))

    def describe_db_cluster_snapshot_attributes(
        self,
        body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of cluster snapshot attribute names and values for a manual DB cluster snapshot. When you
        share snapshots with other Amazon Web Services accounts, DescribeDBClusterSnapshotAttributes returns the restore
        attribute and a list of IDs for the Amazon Web Services accounts that are authorized to copy or restore the
        manual cluster snapshot. If all is included in the list of values for the restore attribute, then the manual
        cluster snapshot is public and can be copied or restored by all Amazon Web Services accounts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_db_cluster_snapshot_attributes(body, request_options=request_options)
        )

    def describe_db_engine_versions(
        self,
        body: ActionDescribeDbEngineVersionsRequest | ActionDescribeDbEngineVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of the available engines.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_engine_versions(body, request_options=request_options))

    def describe_engine_default_cluster_parameters(
        self,
        body: (
            ActionDescribeEngineDefaultClusterParametersRequest
            | ActionDescribeEngineDefaultClusterParametersRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the default engine and system parameter information for the cluster database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_engine_default_cluster_parameters(body, request_options=request_options)
        )

    def describe_event_categories(
        self,
        body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Displays a list of categories for all event source types, or, if specified, for a specified source type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_event_categories(body, request_options=request_options))

    def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns events related to instances, security groups, snapshots, and DB parameter groups for the past 14
        days. You can obtain events specific to a particular DB instance, security group, snapshot, or parameter group
        by providing the name as a parameter. By default, the events of the past hour are returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_events(body, request_options=request_options))

    def describe_orderable_db_instance_options(
        self,
        body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of orderable instance options for the specified engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_orderable_db_instance_options(body, request_options=request_options)
        )

    def describe_pending_maintenance_actions(
        self,
        body: ActionDescribePendingMaintenanceActionsRequest | ActionDescribePendingMaintenanceActionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of resources (for example, instances) that have at least one pending maintenance action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_pending_maintenance_actions(body, request_options=request_options)
        )

    def describe_serverless_v2_platform_versions(
        self,
        body: ActionDescribeServerlessV2PlatformVersionsRequest | ActionDescribeServerlessV2PlatformVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the properties of specific platform versions for Amazon DocumentDB Serverless v2.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_serverless_v2_platform_versions(body, request_options=request_options)
        )

    def failover_db_cluster(
        self,
        body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Forces a failover for a cluster. A failover for a cluster promotes one of the Amazon DocumentDB replicas
        (read-only instances) in the cluster to be the primary instance (the cluster writer). If the primary instance
        fails, Amazon DocumentDB automatically fails over to an Amazon DocumentDB replica, if one exists. You can force
        a failover when you want to simulate a failure of a primary instance for testing.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault InvalidDBClusterStateFault; InvalidDBInstanceStateFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.failover_db_cluster(body, request_options=request_options))

    def failover_global_cluster(
        self,
        body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Promotes the specified secondary DB cluster to be the primary DB cluster in the global cluster when failing
        over a global cluster occurs. Use this operation to respond to an unplanned event, such as a regional disaster
        in the primary region. Failing over can result in a loss of write transaction data that wasn't replicated to the
        chosen secondary before the failover event occurred. However, the recovery process that promotes a DB instance
        on the chosen seconday DB cluster to be the primary writer DB instance guarantees that the data is in a
        transactionally consistent state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidDBClusterStateFault;
                InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.failover_global_cluster(body, request_options=request_options))

    def get_pending_maintenance_action(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPendingMaintenanceActionOutput:
        """Retrieves all maintenance actions that are pending.

        Args:
            resource_arn: Retrieves pending maintenance actions for a specific Amazon Resource Name (ARN).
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
            self._with_raw_response.get_pending_maintenance_action(resource_arn, request_options=request_options)
        )

    def list_cluster_snapshots2(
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
            self._with_raw_response.list_cluster_snapshots2(
                cluster_arn=cluster_arn,
                next_token=next_token,
                max_results=max_results,
                snapshot_type=snapshot_type,
                request_options=request_options,
            ),
        )

    def list_clusters2(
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
            self._with_raw_response.list_clusters2(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_pending_maintenance_actions(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPendingMaintenanceActionsOutput:
        """Retrieves a list of all maintenance actions that are pending.

        Args:
            next_token: An optional pagination token provided by a previous request. If this parameter is specified, the
                response includes only records beyond the marker, up to the value specified by maxResults.
            max_results: The maximum number of results to include in the response. If more records exist than the
                specified maxResults value, a pagination token (marker) is included in the response so that the
                remaining results can be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_pending_maintenance_actions(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def modify_db_cluster_snapshot_attribute(
        self,
        body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an attribute and values to, or removes an attribute and values from, a manual cluster snapshot. To share
        a manual cluster snapshot with other Amazon Web Services accounts, specify restore as the AttributeName, and use
        the ValuesToAdd parameter to add a list of IDs of the Amazon Web Services accounts that are authorized to
        restore the manual cluster snapshot. Use the value all to make the manual cluster snapshot public, which means
        that it can be copied or restored by all Amazon Web Services accounts. Do not add the all value for any manual
        cluster snapshots that contain private information that you don't want available to all Amazon Web Services
        accounts. If a manual cluster snapshot is encrypted, it can be shared, but only by specifying a list of
        authorized Amazon Web Services account IDs for the ValuesToAdd parameter. You can't use all as a value for that
        parameter in this case.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault InvalidDBClusterSnapshotStateFault;
                SharedSnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_db_cluster_snapshot_attribute(body, request_options=request_options)
        )

    def modify_db_instance(
        self,
        body: ActionModifyDbInstanceRequest | ActionModifyDbInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies settings for an instance. You can change one or more database configuration parameters by specifying
        these parameters and the new values in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthorizationNotFoundFault; CertificateNotFoundFault; DBInstanceNotFoundFault;
                DBParameterGroupNotFoundFault; DBSecurityGroupNotFoundFault DBInstanceAlreadyExistsFault;
                DBUpgradeDependencyFailureFault; InsufficientDBInstanceCapacityFault; InvalidDBInstanceStateFault;
                InvalidDBSecurityGroupStateFault; InvalidVPCNetworkStateFault; StorageQuotaExceededFault;
                StorageTypeNotSupportedFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_db_instance(body, request_options=request_options))

    def reboot_db_instance(
        self,
        body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """You might need to reboot your instance, usually for maintenance reasons. For example, if you make certain
        changes, or if you change the cluster parameter group that is associated with the instance, you must reboot the
        instance for the changes to take effect. Rebooting an instance restarts the database engine service. Rebooting
        an instance results in a momentary outage, during which the instance status is set to rebooting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBInstanceNotFoundFault InvalidDBInstanceStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reboot_db_instance(body, request_options=request_options))

    def remove_from_global_cluster(
        self,
        body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches an Amazon DocumentDB secondary cluster from a global cluster. The cluster becomes a standalone
        cluster with read-write capability instead of being read-only and receiving data from a primary in a different
        region. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidGlobalClusterStateFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.remove_from_global_cluster(body, request_options=request_options))

    def remove_source_identifier_from_subscription(
        self,
        body: (
            ActionRemoveSourceIdentifierFromSubscriptionRequest
            | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a source identifier from an existing Amazon DocumentDB event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SourceNotFoundFault; SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.remove_source_identifier_from_subscription(body, request_options=request_options)
        )

    def restore_cluster_from_snapshot(
        self,
        snapshot_arn: str,
        *,
        body: ClusterSnapshotRestoreRequest | ClusterSnapshotRestoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RestoreClusterFromSnapshotOutput:
        """Restores an elastic cluster from a snapshot.

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot.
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
        return unwrap(
            self._with_raw_response.restore_cluster_from_snapshot(
                snapshot_arn, body=body, request_options=request_options
            ),
        )

    def start_cluster(
        self, cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StartClusterOutput:
        """Restarts the stopped elastic cluster that is specified by clusterARN.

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
        return unwrap(self._with_raw_response.start_cluster(cluster_arn, request_options=request_options))

    def stop_cluster(
        self, cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StopClusterOutput:
        """Stops the running elastic cluster that is specified by clusterArn. The elastic cluster must be in the
        available state.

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
        return unwrap(self._with_raw_response.stop_cluster(cluster_arn, request_options=request_options))

    def switchover_global_cluster(
        self,
        body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Switches over the specified secondary Amazon DocumentDB cluster to be the new primary Amazon DocumentDB
        cluster in the global database cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidDBClusterStateFault;
                InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.switchover_global_cluster(body, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def add_source_identifier_to_subscription(
        self,
        body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a source identifier to an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SourceNotFoundFault; SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.add_source_identifier_to_subscription(body, request_options=request_options)
        )

    async def apply_pending_maintenance_action(
        self,
        body: ActionApplyPendingMaintenanceActionRequest | ActionApplyPendingMaintenanceActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Applies a pending maintenance action to a resource (for example, to an Amazon DocumentDB instance).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidDBClusterStateFault; InvalidDBInstanceStateFault ResourceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.apply_pending_maintenance_action(body, request_options=request_options)
        )

    async def apply_pending_maintenance_action1(
        self,
        *,
        body: PendingActionRequest | PendingActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApplyPendingMaintenanceActionOutput:
        """The type of pending maintenance action to be applied to the resource.

        Args:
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
            await self._with_raw_response.apply_pending_maintenance_action1(body=body, request_options=request_options)
        )

    async def copy_cluster_snapshot(
        self,
        snapshot_arn: str,
        *,
        body: ClusterSnapshotCopyRequest | ClusterSnapshotCopyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CopyClusterSnapshotOutput:
        """Copies a snapshot of an elastic cluster.

        Args:
            snapshot_arn: The Amazon Resource Name (ARN) identifier of the elastic cluster snapshot.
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
        return unwrap(
            await self._with_raw_response.copy_cluster_snapshot(
                snapshot_arn, body=body, request_options=request_options
            ),
        )

    async def copy_db_cluster_parameter_group(
        self,
        body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Copies the specified cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupAlreadyExistsFault; DBParameterGroupQuotaExceededFault
                DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.copy_db_cluster_parameter_group(body, request_options=request_options)
        )

    async def copy_db_cluster_snapshot(
        self,
        body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Copies a snapshot of a cluster. To copy a cluster snapshot from a shared manual cluster snapshot,
        SourceDBClusterSnapshotIdentifier must be the Amazon Resource Name (ARN) of the shared cluster snapshot. You can
        only copy a shared DB cluster snapshot, whether encrypted or not, in the same Amazon Web Services Region. To
        cancel the copy operation after it is in progress, delete the target cluster snapshot identified by
        TargetDBClusterSnapshotIdentifier while that cluster snapshot is in the copying status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotAlreadyExistsFault; InvalidDBClusterSnapshotStateFault;
                InvalidDBClusterStateFault; KMSKeyNotAccessibleFault; SnapshotQuotaExceededFault
                DBClusterSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.copy_db_cluster_snapshot(body, request_options=request_options))

    async def delete_db_instance(
        self,
        body: ActionDeleteDbInstanceRequest | ActionDeleteDbInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a previously provisioned instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBInstanceNotFoundFault DBSnapshotAlreadyExistsFault; InvalidDBClusterStateFault;
                InvalidDBInstanceStateFault; SnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_db_instance(body, request_options=request_options))

    async def describe_certificates(
        self,
        body: ActionDescribeCertificatesRequest | ActionDescribeCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of certificate authority (CA) certificates provided by Amazon DocumentDB for this Amazon Web
        Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_certificates(body, request_options=request_options))

    async def describe_db_cluster_parameters(
        self,
        body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the detailed parameter list for a particular cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_db_cluster_parameters(body, request_options=request_options)
        )

    async def describe_db_cluster_snapshot_attributes(
        self,
        body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of cluster snapshot attribute names and values for a manual DB cluster snapshot. When you
        share snapshots with other Amazon Web Services accounts, DescribeDBClusterSnapshotAttributes returns the restore
        attribute and a list of IDs for the Amazon Web Services accounts that are authorized to copy or restore the
        manual cluster snapshot. If all is included in the list of values for the restore attribute, then the manual
        cluster snapshot is public and can be copied or restored by all Amazon Web Services accounts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_db_cluster_snapshot_attributes(body, request_options=request_options)
        )

    async def describe_db_engine_versions(
        self,
        body: ActionDescribeDbEngineVersionsRequest | ActionDescribeDbEngineVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of the available engines.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_db_engine_versions(body, request_options=request_options))

    async def describe_engine_default_cluster_parameters(
        self,
        body: (
            ActionDescribeEngineDefaultClusterParametersRequest
            | ActionDescribeEngineDefaultClusterParametersRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the default engine and system parameter information for the cluster database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_engine_default_cluster_parameters(
                body, request_options=request_options
            ),
        )

    async def describe_event_categories(
        self,
        body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Displays a list of categories for all event source types, or, if specified, for a specified source type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_event_categories(body, request_options=request_options))

    async def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns events related to instances, security groups, snapshots, and DB parameter groups for the past 14
        days. You can obtain events specific to a particular DB instance, security group, snapshot, or parameter group
        by providing the name as a parameter. By default, the events of the past hour are returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_events(body, request_options=request_options))

    async def describe_orderable_db_instance_options(
        self,
        body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of orderable instance options for the specified engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_orderable_db_instance_options(body, request_options=request_options)
        )

    async def describe_pending_maintenance_actions(
        self,
        body: ActionDescribePendingMaintenanceActionsRequest | ActionDescribePendingMaintenanceActionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of resources (for example, instances) that have at least one pending maintenance action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_pending_maintenance_actions(body, request_options=request_options)
        )

    async def describe_serverless_v2_platform_versions(
        self,
        body: ActionDescribeServerlessV2PlatformVersionsRequest | ActionDescribeServerlessV2PlatformVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the properties of specific platform versions for Amazon DocumentDB Serverless v2.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_serverless_v2_platform_versions(
                body, request_options=request_options
            ),
        )

    async def failover_db_cluster(
        self,
        body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Forces a failover for a cluster. A failover for a cluster promotes one of the Amazon DocumentDB replicas
        (read-only instances) in the cluster to be the primary instance (the cluster writer). If the primary instance
        fails, Amazon DocumentDB automatically fails over to an Amazon DocumentDB replica, if one exists. You can force
        a failover when you want to simulate a failure of a primary instance for testing.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault InvalidDBClusterStateFault; InvalidDBInstanceStateFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.failover_db_cluster(body, request_options=request_options))

    async def failover_global_cluster(
        self,
        body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Promotes the specified secondary DB cluster to be the primary DB cluster in the global cluster when failing
        over a global cluster occurs. Use this operation to respond to an unplanned event, such as a regional disaster
        in the primary region. Failing over can result in a loss of write transaction data that wasn't replicated to the
        chosen secondary before the failover event occurred. However, the recovery process that promotes a DB instance
        on the chosen seconday DB cluster to be the primary writer DB instance guarantees that the data is in a
        transactionally consistent state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidDBClusterStateFault;
                InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.failover_global_cluster(body, request_options=request_options))

    async def get_pending_maintenance_action(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPendingMaintenanceActionOutput:
        """Retrieves all maintenance actions that are pending.

        Args:
            resource_arn: Retrieves pending maintenance actions for a specific Amazon Resource Name (ARN).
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
            await self._with_raw_response.get_pending_maintenance_action(resource_arn, request_options=request_options)
        )

    async def list_cluster_snapshots2(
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
            await self._with_raw_response.list_cluster_snapshots2(
                cluster_arn=cluster_arn,
                next_token=next_token,
                max_results=max_results,
                snapshot_type=snapshot_type,
                request_options=request_options,
            ),
        )

    async def list_clusters2(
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
            await self._with_raw_response.list_clusters2(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_pending_maintenance_actions(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPendingMaintenanceActionsOutput:
        """Retrieves a list of all maintenance actions that are pending.

        Args:
            next_token: An optional pagination token provided by a previous request. If this parameter is specified, the
                response includes only records beyond the marker, up to the value specified by maxResults.
            max_results: The maximum number of results to include in the response. If more records exist than the
                specified maxResults value, a pagination token (marker) is included in the response so that the
                remaining results can be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_pending_maintenance_actions(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def modify_db_cluster_snapshot_attribute(
        self,
        body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an attribute and values to, or removes an attribute and values from, a manual cluster snapshot. To share
        a manual cluster snapshot with other Amazon Web Services accounts, specify restore as the AttributeName, and use
        the ValuesToAdd parameter to add a list of IDs of the Amazon Web Services accounts that are authorized to
        restore the manual cluster snapshot. Use the value all to make the manual cluster snapshot public, which means
        that it can be copied or restored by all Amazon Web Services accounts. Do not add the all value for any manual
        cluster snapshots that contain private information that you don't want available to all Amazon Web Services
        accounts. If a manual cluster snapshot is encrypted, it can be shared, but only by specifying a list of
        authorized Amazon Web Services account IDs for the ValuesToAdd parameter. You can't use all as a value for that
        parameter in this case.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault InvalidDBClusterSnapshotStateFault;
                SharedSnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_db_cluster_snapshot_attribute(body, request_options=request_options)
        )

    async def modify_db_instance(
        self,
        body: ActionModifyDbInstanceRequest | ActionModifyDbInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies settings for an instance. You can change one or more database configuration parameters by specifying
        these parameters and the new values in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthorizationNotFoundFault; CertificateNotFoundFault; DBInstanceNotFoundFault;
                DBParameterGroupNotFoundFault; DBSecurityGroupNotFoundFault DBInstanceAlreadyExistsFault;
                DBUpgradeDependencyFailureFault; InsufficientDBInstanceCapacityFault; InvalidDBInstanceStateFault;
                InvalidDBSecurityGroupStateFault; InvalidVPCNetworkStateFault; StorageQuotaExceededFault;
                StorageTypeNotSupportedFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_db_instance(body, request_options=request_options))

    async def reboot_db_instance(
        self,
        body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """You might need to reboot your instance, usually for maintenance reasons. For example, if you make certain
        changes, or if you change the cluster parameter group that is associated with the instance, you must reboot the
        instance for the changes to take effect. Rebooting an instance restarts the database engine service. Rebooting
        an instance results in a momentary outage, during which the instance status is set to rebooting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBInstanceNotFoundFault InvalidDBInstanceStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reboot_db_instance(body, request_options=request_options))

    async def remove_from_global_cluster(
        self,
        body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches an Amazon DocumentDB secondary cluster from a global cluster. The cluster becomes a standalone
        cluster with read-write capability instead of being read-only and receiving data from a primary in a different
        region. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidGlobalClusterStateFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.remove_from_global_cluster(body, request_options=request_options))

    async def remove_source_identifier_from_subscription(
        self,
        body: (
            ActionRemoveSourceIdentifierFromSubscriptionRequest
            | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a source identifier from an existing Amazon DocumentDB event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SourceNotFoundFault; SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_source_identifier_from_subscription(
                body, request_options=request_options
            ),
        )

    async def restore_cluster_from_snapshot(
        self,
        snapshot_arn: str,
        *,
        body: ClusterSnapshotRestoreRequest | ClusterSnapshotRestoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RestoreClusterFromSnapshotOutput:
        """Restores an elastic cluster from a snapshot.

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot.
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
        return unwrap(
            await self._with_raw_response.restore_cluster_from_snapshot(
                snapshot_arn, body=body, request_options=request_options
            ),
        )

    async def start_cluster(
        self, cluster_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StartClusterOutput:
        """Restarts the stopped elastic cluster that is specified by clusterARN.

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
        return unwrap(await self._with_raw_response.start_cluster(cluster_arn, request_options=request_options))

    async def stop_cluster(
        self, cluster_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StopClusterOutput:
        """Stops the running elastic cluster that is specified by clusterArn. The elastic cluster must be in the
        available state.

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
        return unwrap(await self._with_raw_response.stop_cluster(cluster_arn, request_options=request_options))

    async def switchover_global_cluster(
        self,
        body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Switches over the specified secondary Amazon DocumentDB cluster to be the new primary Amazon DocumentDB
        cluster in the global database cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidDBClusterStateFault;
                InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.switchover_global_cluster(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_source_identifier_to_subscription(
        self,
        body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddSourceIdentifierToSubscriptionErrorBody]:
        """Adds a source identifier to an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddSourceIdentifierToSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_source_identifier_to_subscription_error_mapper,
            request_options=request_options,
        )

    def apply_pending_maintenance_action(
        self,
        body: ActionApplyPendingMaintenanceActionRequest | ActionApplyPendingMaintenanceActionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ApplyPendingMaintenanceActionErrorBody]:
        """Applies a pending maintenance action to a resource (for example, to an Amazon DocumentDB instance).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ApplyPendingMaintenanceAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionApplyPendingMaintenanceActionRequest | ActionApplyPendingMaintenanceActionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=apply_pending_maintenance_action_error_mapper,
            request_options=request_options,
        )

    def apply_pending_maintenance_action1(
        self,
        *,
        body: PendingActionRequest | PendingActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApplyPendingMaintenanceActionOutput, ApplyPendingMaintenanceAction1ErrorBody]:
        """The type of pending maintenance action to be applied to the resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/pending-action"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PendingActionRequest | PendingActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ApplyPendingMaintenanceActionOutput],
            error_mapper=apply_pending_maintenance_action1_error_mapper,
            request_options=request_options,
        )

    def copy_cluster_snapshot(
        self,
        snapshot_arn: str,
        *,
        body: ClusterSnapshotCopyRequest | ClusterSnapshotCopyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CopyClusterSnapshotOutput, CopyClusterSnapshotErrorBody]:
        """Copies a snapshot of an elastic cluster.

        Args:
            snapshot_arn: The Amazon Resource Name (ARN) identifier of the elastic cluster snapshot.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshot/{snapshotArn}/copy"
            ),
            path_params=[param[str]("snapshotArn", snapshot_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterSnapshotCopyRequest | ClusterSnapshotCopyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CopyClusterSnapshotOutput],
            error_mapper=copy_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    def copy_db_cluster_parameter_group(
        self,
        body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyDbClusterParameterGroupErrorBody]:
        """Copies the specified cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=copy_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )

    def copy_db_cluster_snapshot(
        self,
        body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyDbClusterSnapshotErrorBody]:
        """Copies a snapshot of a cluster. To copy a cluster snapshot from a shared manual cluster snapshot,
        SourceDBClusterSnapshotIdentifier must be the Amazon Resource Name (ARN) of the shared cluster snapshot. You can
        only copy a shared DB cluster snapshot, whether encrypted or not, in the same Amazon Web Services Region. To
        cancel the copy operation after it is in progress, delete the target cluster snapshot identified by
        TargetDBClusterSnapshotIdentifier while that cluster snapshot is in the copying status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=copy_db_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    def delete_db_instance(
        self,
        body: ActionDeleteDbInstanceRequest | ActionDeleteDbInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbInstanceErrorBody]:
        """Deletes a previously provisioned instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteDbInstanceRequest | ActionDeleteDbInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_db_instance_error_mapper,
            request_options=request_options,
        )

    def describe_certificates(
        self,
        body: ActionDescribeCertificatesRequest | ActionDescribeCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCertificatesErrorBody]:
        """Returns a list of certificate authority (CA) certificates provided by Amazon DocumentDB for this Amazon Web
        Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCertificatesRequest | ActionDescribeCertificatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_certificates_error_mapper,
            request_options=request_options,
        )

    def describe_db_cluster_parameters(
        self,
        body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterParametersErrorBody]:
        """Returns the detailed parameter list for a particular cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_cluster_parameters_error_mapper,
            request_options=request_options,
        )

    def describe_db_cluster_snapshot_attributes(
        self,
        body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterSnapshotAttributesErrorBody]:
        """Returns a list of cluster snapshot attribute names and values for a manual DB cluster snapshot. When you
        share snapshots with other Amazon Web Services accounts, DescribeDBClusterSnapshotAttributes returns the restore
        attribute and a list of IDs for the Amazon Web Services accounts that are authorized to copy or restore the
        manual cluster snapshot. If all is included in the list of values for the restore attribute, then the manual
        cluster snapshot is public and can be copied or restored by all Amazon Web Services accounts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterSnapshotAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeDbClusterSnapshotAttributesRequest
                        | ActionDescribeDbClusterSnapshotAttributesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_cluster_snapshot_attributes_error_mapper,
            request_options=request_options,
        )

    def describe_db_engine_versions(
        self,
        body: ActionDescribeDbEngineVersionsRequest | ActionDescribeDbEngineVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of the available engines.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBEngineVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbEngineVersionsRequest | ActionDescribeDbEngineVersionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_engine_default_cluster_parameters(
        self,
        body: (
            ActionDescribeEngineDefaultClusterParametersRequest
            | ActionDescribeEngineDefaultClusterParametersRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the default engine and system parameter information for the cluster database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEngineDefaultClusterParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeEngineDefaultClusterParametersRequest
                        | ActionDescribeEngineDefaultClusterParametersRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_event_categories(
        self,
        body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Displays a list of categories for all event source types, or, if specified, for a specified source type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEventCategories"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns events related to instances, security groups, snapshots, and DB parameter groups for the past 14
        days. You can obtain events specific to a particular DB instance, security group, snapshot, or parameter group
        by providing the name as a parameter. By default, the events of the past hour are returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeEventsRequest | ActionDescribeEventsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_orderable_db_instance_options(
        self,
        body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of orderable instance options for the specified engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeOrderableDBInstanceOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeOrderableDbInstanceOptionsRequest
                        | ActionDescribeOrderableDbInstanceOptionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_pending_maintenance_actions(
        self,
        body: ActionDescribePendingMaintenanceActionsRequest | ActionDescribePendingMaintenanceActionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePendingMaintenanceActionsErrorBody]:
        """Returns a list of resources (for example, instances) that have at least one pending maintenance action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribePendingMaintenanceActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribePendingMaintenanceActionsRequest | ActionDescribePendingMaintenanceActionsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_pending_maintenance_actions_error_mapper,
            request_options=request_options,
        )

    def describe_serverless_v2_platform_versions(
        self,
        body: ActionDescribeServerlessV2PlatformVersionsRequest | ActionDescribeServerlessV2PlatformVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the properties of specific platform versions for Amazon DocumentDB Serverless v2.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeServerlessV2PlatformVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeServerlessV2PlatformVersionsRequest
                        | ActionDescribeServerlessV2PlatformVersionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def failover_db_cluster(
        self,
        body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FailoverDbClusterErrorBody]:
        """Forces a failover for a cluster. A failover for a cluster promotes one of the Amazon DocumentDB replicas
        (read-only instances) in the cluster to be the primary instance (the cluster writer). If the primary instance
        fails, Amazon DocumentDB automatically fails over to an Amazon DocumentDB replica, if one exists. You can force
        a failover when you want to simulate a failure of a primary instance for testing.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=FailoverDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=failover_db_cluster_error_mapper,
            request_options=request_options,
        )

    def failover_global_cluster(
        self,
        body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FailoverGlobalClusterErrorBody]:
        """Promotes the specified secondary DB cluster to be the primary DB cluster in the global cluster when failing
        over a global cluster occurs. Use this operation to respond to an unplanned event, such as a regional disaster
        in the primary region. Failing over can result in a loss of write transaction data that wasn't replicated to the
        chosen secondary before the failover event occurred. However, the recovery process that promotes a DB instance
        on the chosen seconday DB cluster to be the primary writer DB instance guarantees that the data is in a
        transactionally consistent state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=FailoverGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=failover_global_cluster_error_mapper,
            request_options=request_options,
        )

    def get_pending_maintenance_action(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPendingMaintenanceActionOutput, GetPendingMaintenanceActionErrorBody]:
        """Retrieves all maintenance actions that are pending.

        Args:
            resource_arn: Retrieves pending maintenance actions for a specific Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/pending-action/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPendingMaintenanceActionOutput],
            error_mapper=get_pending_maintenance_action_error_mapper,
            request_options=request_options,
        )

    def list_cluster_snapshots2(
        self,
        *,
        cluster_arn: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        snapshot_type: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClusterSnapshotsOutput, ListClusterSnapshots2ErrorBody]:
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
            error_mapper=list_cluster_snapshots2_error_mapper,
            request_options=request_options,
        )

    def list_clusters2(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClustersOutput, ListClusters2ErrorBody]:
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
            error_mapper=list_clusters2_error_mapper,
            request_options=request_options,
        )

    def list_pending_maintenance_actions(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPendingMaintenanceActionsOutput, ListPendingMaintenanceActionsErrorBody]:
        """Retrieves a list of all maintenance actions that are pending.

        Args:
            next_token: An optional pagination token provided by a previous request. If this parameter is specified, the
                response includes only records beyond the marker, up to the value specified by maxResults.
            max_results: The maximum number of results to include in the response. If more records exist than the
                specified maxResults value, a pagination token (marker) is included in the response so that the
                remaining results can be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/pending-actions"
            ),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPendingMaintenanceActionsOutput],
            error_mapper=list_pending_maintenance_actions_error_mapper,
            request_options=request_options,
        )

    def modify_db_cluster_snapshot_attribute(
        self,
        body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbClusterSnapshotAttributeErrorBody]:
        """Adds an attribute and values to, or removes an attribute and values from, a manual cluster snapshot. To share
        a manual cluster snapshot with other Amazon Web Services accounts, specify restore as the AttributeName, and use
        the ValuesToAdd parameter to add a list of IDs of the Amazon Web Services accounts that are authorized to
        restore the manual cluster snapshot. Use the value all to make the manual cluster snapshot public, which means
        that it can be copied or restored by all Amazon Web Services accounts. Do not add the all value for any manual
        cluster snapshots that contain private information that you don't want available to all Amazon Web Services
        accounts. If a manual cluster snapshot is encrypted, it can be shared, but only by specifying a list of
        authorized Amazon Web Services account IDs for the ValuesToAdd parameter. You can't use all as a value for that
        parameter in this case.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBClusterSnapshotAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_db_cluster_snapshot_attribute_error_mapper,
            request_options=request_options,
        )

    def modify_db_instance(
        self,
        body: ActionModifyDbInstanceRequest | ActionModifyDbInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbInstanceErrorBody]:
        """Modifies settings for an instance. You can change one or more database configuration parameters by specifying
        these parameters and the new values in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyDbInstanceRequest | ActionModifyDbInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_db_instance_error_mapper,
            request_options=request_options,
        )

    def reboot_db_instance(
        self,
        body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootDbInstanceErrorBody]:
        """You might need to reboot your instance, usually for maintenance reasons. For example, if you make certain
        changes, or if you change the cluster parameter group that is associated with the instance, you must reboot the
        instance for the changes to take effect. Rebooting an instance restarts the database engine service. Rebooting
        an instance results in a momentary outage, during which the instance status is set to rebooting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebootDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reboot_db_instance_error_mapper,
            request_options=request_options,
        )

    def remove_from_global_cluster(
        self,
        body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveFromGlobalClusterErrorBody]:
        """Detaches an Amazon DocumentDB secondary cluster from a global cluster. The cluster becomes a standalone
        cluster with read-write capability instead of being read-only and receiving data from a primary in a different
        region. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveFromGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_from_global_cluster_error_mapper,
            request_options=request_options,
        )

    def remove_source_identifier_from_subscription(
        self,
        body: (
            ActionRemoveSourceIdentifierFromSubscriptionRequest
            | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveSourceIdentifierFromSubscriptionErrorBody]:
        """Removes a source identifier from an existing Amazon DocumentDB event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveSourceIdentifierFromSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRemoveSourceIdentifierFromSubscriptionRequest
                        | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_source_identifier_from_subscription_error_mapper,
            request_options=request_options,
        )

    def restore_cluster_from_snapshot(
        self,
        snapshot_arn: str,
        *,
        body: ClusterSnapshotRestoreRequest | ClusterSnapshotRestoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RestoreClusterFromSnapshotOutput, RestoreClusterFromSnapshotErrorBody]:
        """Restores an elastic cluster from a snapshot.

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshot/{snapshotArn}/restore"
            ),
            path_params=[param[str]("snapshotArn", snapshot_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterSnapshotRestoreRequest | ClusterSnapshotRestoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RestoreClusterFromSnapshotOutput],
            error_mapper=restore_cluster_from_snapshot_error_mapper,
            request_options=request_options,
        )

    def start_cluster(
        self, cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StartClusterOutput, StartClusterErrorBody]:
        """Restarts the stopped elastic cluster that is specified by clusterARN.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster/{clusterArn}/start"
            ),
            path_params=[param[str]("clusterArn", cluster_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartClusterOutput],
            error_mapper=start_cluster_error_mapper,
            request_options=request_options,
        )

    def stop_cluster(
        self, cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StopClusterOutput, StopClusterErrorBody]:
        """Stops the running elastic cluster that is specified by clusterArn. The elastic cluster must be in the
        available state.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster/{clusterArn}/stop"
            ),
            path_params=[param[str]("clusterArn", cluster_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopClusterOutput],
            error_mapper=stop_cluster_error_mapper,
            request_options=request_options,
        )

    def switchover_global_cluster(
        self,
        body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SwitchoverGlobalClusterErrorBody]:
        """Switches over the specified secondary Amazon DocumentDB cluster to be the new primary Amazon DocumentDB
        cluster in the global database cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SwitchoverGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=switchover_global_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_source_identifier_to_subscription(
        self,
        body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddSourceIdentifierToSubscriptionErrorBody]:
        """Adds a source identifier to an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddSourceIdentifierToSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_source_identifier_to_subscription_error_mapper,
            request_options=request_options,
        )

    async def apply_pending_maintenance_action(
        self,
        body: ActionApplyPendingMaintenanceActionRequest | ActionApplyPendingMaintenanceActionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ApplyPendingMaintenanceActionErrorBody]:
        """Applies a pending maintenance action to a resource (for example, to an Amazon DocumentDB instance).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ApplyPendingMaintenanceAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionApplyPendingMaintenanceActionRequest | ActionApplyPendingMaintenanceActionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=apply_pending_maintenance_action_error_mapper,
            request_options=request_options,
        )

    async def apply_pending_maintenance_action1(
        self,
        *,
        body: PendingActionRequest | PendingActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApplyPendingMaintenanceActionOutput, ApplyPendingMaintenanceAction1ErrorBody]:
        """The type of pending maintenance action to be applied to the resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/pending-action"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PendingActionRequest | PendingActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ApplyPendingMaintenanceActionOutput],
            error_mapper=apply_pending_maintenance_action1_error_mapper,
            request_options=request_options,
        )

    async def copy_cluster_snapshot(
        self,
        snapshot_arn: str,
        *,
        body: ClusterSnapshotCopyRequest | ClusterSnapshotCopyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CopyClusterSnapshotOutput, CopyClusterSnapshotErrorBody]:
        """Copies a snapshot of an elastic cluster.

        Args:
            snapshot_arn: The Amazon Resource Name (ARN) identifier of the elastic cluster snapshot.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshot/{snapshotArn}/copy"
            ),
            path_params=[param[str]("snapshotArn", snapshot_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterSnapshotCopyRequest | ClusterSnapshotCopyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CopyClusterSnapshotOutput],
            error_mapper=copy_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    async def copy_db_cluster_parameter_group(
        self,
        body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyDbClusterParameterGroupErrorBody]:
        """Copies the specified cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=copy_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def copy_db_cluster_snapshot(
        self,
        body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyDbClusterSnapshotErrorBody]:
        """Copies a snapshot of a cluster. To copy a cluster snapshot from a shared manual cluster snapshot,
        SourceDBClusterSnapshotIdentifier must be the Amazon Resource Name (ARN) of the shared cluster snapshot. You can
        only copy a shared DB cluster snapshot, whether encrypted or not, in the same Amazon Web Services Region. To
        cancel the copy operation after it is in progress, delete the target cluster snapshot identified by
        TargetDBClusterSnapshotIdentifier while that cluster snapshot is in the copying status.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=copy_db_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    async def delete_db_instance(
        self,
        body: ActionDeleteDbInstanceRequest | ActionDeleteDbInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbInstanceErrorBody]:
        """Deletes a previously provisioned instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteDbInstanceRequest | ActionDeleteDbInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_db_instance_error_mapper,
            request_options=request_options,
        )

    async def describe_certificates(
        self,
        body: ActionDescribeCertificatesRequest | ActionDescribeCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCertificatesErrorBody]:
        """Returns a list of certificate authority (CA) certificates provided by Amazon DocumentDB for this Amazon Web
        Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCertificatesRequest | ActionDescribeCertificatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_certificates_error_mapper,
            request_options=request_options,
        )

    async def describe_db_cluster_parameters(
        self,
        body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterParametersErrorBody]:
        """Returns the detailed parameter list for a particular cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_cluster_parameters_error_mapper,
            request_options=request_options,
        )

    async def describe_db_cluster_snapshot_attributes(
        self,
        body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterSnapshotAttributesErrorBody]:
        """Returns a list of cluster snapshot attribute names and values for a manual DB cluster snapshot. When you
        share snapshots with other Amazon Web Services accounts, DescribeDBClusterSnapshotAttributes returns the restore
        attribute and a list of IDs for the Amazon Web Services accounts that are authorized to copy or restore the
        manual cluster snapshot. If all is included in the list of values for the restore attribute, then the manual
        cluster snapshot is public and can be copied or restored by all Amazon Web Services accounts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterSnapshotAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeDbClusterSnapshotAttributesRequest
                        | ActionDescribeDbClusterSnapshotAttributesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_cluster_snapshot_attributes_error_mapper,
            request_options=request_options,
        )

    async def describe_db_engine_versions(
        self,
        body: ActionDescribeDbEngineVersionsRequest | ActionDescribeDbEngineVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of the available engines.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBEngineVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbEngineVersionsRequest | ActionDescribeDbEngineVersionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_engine_default_cluster_parameters(
        self,
        body: (
            ActionDescribeEngineDefaultClusterParametersRequest
            | ActionDescribeEngineDefaultClusterParametersRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the default engine and system parameter information for the cluster database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEngineDefaultClusterParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeEngineDefaultClusterParametersRequest
                        | ActionDescribeEngineDefaultClusterParametersRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_event_categories(
        self,
        body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Displays a list of categories for all event source types, or, if specified, for a specified source type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEventCategories"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_events(
        self,
        body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns events related to instances, security groups, snapshots, and DB parameter groups for the past 14
        days. You can obtain events specific to a particular DB instance, security group, snapshot, or parameter group
        by providing the name as a parameter. By default, the events of the past hour are returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeEventsRequest | ActionDescribeEventsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_orderable_db_instance_options(
        self,
        body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of orderable instance options for the specified engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeOrderableDBInstanceOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeOrderableDbInstanceOptionsRequest
                        | ActionDescribeOrderableDbInstanceOptionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_pending_maintenance_actions(
        self,
        body: ActionDescribePendingMaintenanceActionsRequest | ActionDescribePendingMaintenanceActionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePendingMaintenanceActionsErrorBody]:
        """Returns a list of resources (for example, instances) that have at least one pending maintenance action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribePendingMaintenanceActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribePendingMaintenanceActionsRequest | ActionDescribePendingMaintenanceActionsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_pending_maintenance_actions_error_mapper,
            request_options=request_options,
        )

    async def describe_serverless_v2_platform_versions(
        self,
        body: ActionDescribeServerlessV2PlatformVersionsRequest | ActionDescribeServerlessV2PlatformVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the properties of specific platform versions for Amazon DocumentDB Serverless v2.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeServerlessV2PlatformVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeServerlessV2PlatformVersionsRequest
                        | ActionDescribeServerlessV2PlatformVersionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def failover_db_cluster(
        self,
        body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FailoverDbClusterErrorBody]:
        """Forces a failover for a cluster. A failover for a cluster promotes one of the Amazon DocumentDB replicas
        (read-only instances) in the cluster to be the primary instance (the cluster writer). If the primary instance
        fails, Amazon DocumentDB automatically fails over to an Amazon DocumentDB replica, if one exists. You can force
        a failover when you want to simulate a failure of a primary instance for testing.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=FailoverDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=failover_db_cluster_error_mapper,
            request_options=request_options,
        )

    async def failover_global_cluster(
        self,
        body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FailoverGlobalClusterErrorBody]:
        """Promotes the specified secondary DB cluster to be the primary DB cluster in the global cluster when failing
        over a global cluster occurs. Use this operation to respond to an unplanned event, such as a regional disaster
        in the primary region. Failing over can result in a loss of write transaction data that wasn't replicated to the
        chosen secondary before the failover event occurred. However, the recovery process that promotes a DB instance
        on the chosen seconday DB cluster to be the primary writer DB instance guarantees that the data is in a
        transactionally consistent state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=FailoverGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=failover_global_cluster_error_mapper,
            request_options=request_options,
        )

    async def get_pending_maintenance_action(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPendingMaintenanceActionOutput, GetPendingMaintenanceActionErrorBody]:
        """Retrieves all maintenance actions that are pending.

        Args:
            resource_arn: Retrieves pending maintenance actions for a specific Amazon Resource Name (ARN).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/pending-action/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPendingMaintenanceActionOutput],
            error_mapper=get_pending_maintenance_action_error_mapper,
            request_options=request_options,
        )

    async def list_cluster_snapshots2(
        self,
        *,
        cluster_arn: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        snapshot_type: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClusterSnapshotsOutput, ListClusterSnapshots2ErrorBody]:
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
            error_mapper=list_cluster_snapshots2_error_mapper,
            request_options=request_options,
        )

    async def list_clusters2(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClustersOutput, ListClusters2ErrorBody]:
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
            error_mapper=list_clusters2_error_mapper,
            request_options=request_options,
        )

    async def list_pending_maintenance_actions(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPendingMaintenanceActionsOutput, ListPendingMaintenanceActionsErrorBody]:
        """Retrieves a list of all maintenance actions that are pending.

        Args:
            next_token: An optional pagination token provided by a previous request. If this parameter is specified, the
                response includes only records beyond the marker, up to the value specified by maxResults.
            max_results: The maximum number of results to include in the response. If more records exist than the
                specified maxResults value, a pagination token (marker) is included in the response so that the
                remaining results can be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/pending-actions"
            ),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPendingMaintenanceActionsOutput],
            error_mapper=list_pending_maintenance_actions_error_mapper,
            request_options=request_options,
        )

    async def modify_db_cluster_snapshot_attribute(
        self,
        body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbClusterSnapshotAttributeErrorBody]:
        """Adds an attribute and values to, or removes an attribute and values from, a manual cluster snapshot. To share
        a manual cluster snapshot with other Amazon Web Services accounts, specify restore as the AttributeName, and use
        the ValuesToAdd parameter to add a list of IDs of the Amazon Web Services accounts that are authorized to
        restore the manual cluster snapshot. Use the value all to make the manual cluster snapshot public, which means
        that it can be copied or restored by all Amazon Web Services accounts. Do not add the all value for any manual
        cluster snapshots that contain private information that you don't want available to all Amazon Web Services
        accounts. If a manual cluster snapshot is encrypted, it can be shared, but only by specifying a list of
        authorized Amazon Web Services account IDs for the ValuesToAdd parameter. You can't use all as a value for that
        parameter in this case.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBClusterSnapshotAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_db_cluster_snapshot_attribute_error_mapper,
            request_options=request_options,
        )

    async def modify_db_instance(
        self,
        body: ActionModifyDbInstanceRequest | ActionModifyDbInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbInstanceErrorBody]:
        """Modifies settings for an instance. You can change one or more database configuration parameters by specifying
        these parameters and the new values in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyDbInstanceRequest | ActionModifyDbInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_db_instance_error_mapper,
            request_options=request_options,
        )

    async def reboot_db_instance(
        self,
        body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootDbInstanceErrorBody]:
        """You might need to reboot your instance, usually for maintenance reasons. For example, if you make certain
        changes, or if you change the cluster parameter group that is associated with the instance, you must reboot the
        instance for the changes to take effect. Rebooting an instance restarts the database engine service. Rebooting
        an instance results in a momentary outage, during which the instance status is set to rebooting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebootDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reboot_db_instance_error_mapper,
            request_options=request_options,
        )

    async def remove_from_global_cluster(
        self,
        body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveFromGlobalClusterErrorBody]:
        """Detaches an Amazon DocumentDB secondary cluster from a global cluster. The cluster becomes a standalone
        cluster with read-write capability instead of being read-only and receiving data from a primary in a different
        region. This action only applies to Amazon DocumentDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveFromGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_from_global_cluster_error_mapper,
            request_options=request_options,
        )

    async def remove_source_identifier_from_subscription(
        self,
        body: (
            ActionRemoveSourceIdentifierFromSubscriptionRequest
            | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveSourceIdentifierFromSubscriptionErrorBody]:
        """Removes a source identifier from an existing Amazon DocumentDB event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveSourceIdentifierFromSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRemoveSourceIdentifierFromSubscriptionRequest
                        | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_source_identifier_from_subscription_error_mapper,
            request_options=request_options,
        )

    async def restore_cluster_from_snapshot(
        self,
        snapshot_arn: str,
        *,
        body: ClusterSnapshotRestoreRequest | ClusterSnapshotRestoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RestoreClusterFromSnapshotOutput, RestoreClusterFromSnapshotErrorBody]:
        """Restores an elastic cluster from a snapshot.

        Args:
            snapshot_arn: The ARN identifier of the elastic cluster snapshot.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster-snapshot/{snapshotArn}/restore"
            ),
            path_params=[param[str]("snapshotArn", snapshot_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterSnapshotRestoreRequest | ClusterSnapshotRestoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RestoreClusterFromSnapshotOutput],
            error_mapper=restore_cluster_from_snapshot_error_mapper,
            request_options=request_options,
        )

    async def start_cluster(
        self, cluster_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StartClusterOutput, StartClusterErrorBody]:
        """Restarts the stopped elastic cluster that is specified by clusterARN.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster/{clusterArn}/start"
            ),
            path_params=[param[str]("clusterArn", cluster_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartClusterOutput],
            error_mapper=start_cluster_error_mapper,
            request_options=request_options,
        )

    async def stop_cluster(
        self, cluster_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StopClusterOutput, StopClusterErrorBody]:
        """Stops the running elastic cluster that is specified by clusterArn. The elastic cluster must be in the
        available state.

        Args:
            cluster_arn: The ARN identifier of the elastic cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/cluster/{clusterArn}/stop"
            ),
            path_params=[param[str]("clusterArn", cluster_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopClusterOutput],
            error_mapper=stop_cluster_error_mapper,
            request_options=request_options,
        )

    async def switchover_global_cluster(
        self,
        body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SwitchoverGlobalClusterErrorBody]:
        """Switches over the specified secondary Amazon DocumentDB cluster to be the new primary Amazon DocumentDB
        cluster in the global database cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SwitchoverGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=switchover_global_cluster_error_mapper,
            request_options=request_options,
        )
