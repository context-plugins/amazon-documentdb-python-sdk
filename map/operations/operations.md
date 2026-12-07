<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_documentdb/apis/operations.py` · 32 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.add_source_identifier_to_subscription

- **Route**: `POST /?Action=AddSourceIdentifierToSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_source_identifier_to_subscription(body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddSourceIdentifierToSubscriptionErrorBody]`
- **Error**: `AddSourceIdentifierToSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddSourceIdentifierToSubscriptionRequest` | `amazon_documentdb/models/action_add_source_identifier_to_subscription_request.py` |
| `ActionAddSourceIdentifierToSubscriptionRequestDict` | `amazon_documentdb/models/action_add_source_identifier_to_subscription_request.py` |
| `AddSourceIdentifierToSubscriptionErrorBody` | `amazon_documentdb/errors/add_source_identifier_to_subscription_error.py` |

### client.operations.apply_pending_maintenance_action

- **Route**: `POST /?Action=ApplyPendingMaintenanceAction`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def apply_pending_maintenance_action(body: ActionApplyPendingMaintenanceActionRequest | ActionApplyPendingMaintenanceActionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ApplyPendingMaintenanceActionErrorBody]`
- **Error**: `ApplyPendingMaintenanceActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionApplyPendingMaintenanceActionRequest` | `amazon_documentdb/models/action_apply_pending_maintenance_action_request.py` |
| `ActionApplyPendingMaintenanceActionRequestDict` | `amazon_documentdb/models/action_apply_pending_maintenance_action_request.py` |
| `ApplyPendingMaintenanceActionErrorBody` | `amazon_documentdb/errors/apply_pending_maintenance_action_error.py` |

### client.operations.apply_pending_maintenance_action1

- **Route**: `POST /pending-action`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def apply_pending_maintenance_action1(*, body: PendingActionRequest | PendingActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApplyPendingMaintenanceActionOutput`
- **Returns (raw)**: `ApiResult[ApplyPendingMaintenanceActionOutput, ApplyPendingMaintenanceAction1ErrorBody]`
- **Error**: `ApplyPendingMaintenanceAction1ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PendingActionRequest` | `amazon_documentdb/models/pending_action_request.py` |
| `PendingActionRequestDict` | `amazon_documentdb/models/pending_action_request.py` |
| `ApplyPendingMaintenanceActionOutput` | `amazon_documentdb/models/apply_pending_maintenance_action_output.py` |
| `ApplyPendingMaintenanceAction1ErrorBody` | `amazon_documentdb/errors/apply_pending_maintenance_action1_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_documentdb/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.operations.copy_cluster_snapshot

- **Route**: `POST /cluster-snapshot/{snapshotArn}/copy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def copy_cluster_snapshot(snapshot_arn: str, *, body: ClusterSnapshotCopyRequest | ClusterSnapshotCopyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `snapshot_arn`
- **Params**: `snapshot_arn` — path `snapshotArn` · `body` — JSON body
- **Returns (parsed)**: `CopyClusterSnapshotOutput`
- **Returns (raw)**: `ApiResult[CopyClusterSnapshotOutput, CopyClusterSnapshotErrorBody]`
- **Error**: `CopyClusterSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClusterSnapshotCopyRequest` | `amazon_documentdb/models/cluster_snapshot_copy_request.py` |
| `ClusterSnapshotCopyRequestDict` | `amazon_documentdb/models/cluster_snapshot_copy_request.py` |
| `CopyClusterSnapshotOutput` | `amazon_documentdb/models/copy_cluster_snapshot_output.py` |
| `CopyClusterSnapshotErrorBody` | `amazon_documentdb/errors/copy_cluster_snapshot_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_documentdb/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_documentdb/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.operations.copy_db_cluster_parameter_group

- **Route**: `POST /?Action=CopyDBClusterParameterGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def copy_db_cluster_parameter_group(body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CopyDbClusterParameterGroupErrorBody]`
- **Error**: `CopyDbClusterParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCopyDbClusterParameterGroupRequest` | `amazon_documentdb/models/action_copy_db_cluster_parameter_group_request.py` |
| `ActionCopyDbClusterParameterGroupRequestDict` | `amazon_documentdb/models/action_copy_db_cluster_parameter_group_request.py` |
| `CopyDbClusterParameterGroupErrorBody` | `amazon_documentdb/errors/copy_db_cluster_parameter_group_error.py` |

### client.operations.copy_db_cluster_snapshot

- **Route**: `POST /?Action=CopyDBClusterSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def copy_db_cluster_snapshot(body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CopyDbClusterSnapshotErrorBody]`
- **Error**: `CopyDbClusterSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCopyDbClusterSnapshotRequest` | `amazon_documentdb/models/action_copy_db_cluster_snapshot_request.py` |
| `ActionCopyDbClusterSnapshotRequestDict` | `amazon_documentdb/models/action_copy_db_cluster_snapshot_request.py` |
| `CopyDbClusterSnapshotErrorBody` | `amazon_documentdb/errors/copy_db_cluster_snapshot_error.py` |

### client.operations.delete_db_instance

- **Route**: `POST /?Action=DeleteDBInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_db_instance(body: ActionDeleteDbInstanceRequest | ActionDeleteDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDbInstanceErrorBody]`
- **Error**: `DeleteDbInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteDbInstanceRequest` | `amazon_documentdb/models/action_delete_db_instance_request.py` |
| `ActionDeleteDbInstanceRequestDict` | `amazon_documentdb/models/action_delete_db_instance_request.py` |
| `DeleteDbInstanceErrorBody` | `amazon_documentdb/errors/delete_db_instance_error.py` |

### client.operations.describe_certificates

- **Route**: `POST /?Action=DescribeCertificates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_certificates(body: ActionDescribeCertificatesRequest | ActionDescribeCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCertificatesErrorBody]`
- **Error**: `DescribeCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeCertificatesRequest` | `amazon_documentdb/models/action_describe_certificates_request.py` |
| `ActionDescribeCertificatesRequestDict` | `amazon_documentdb/models/action_describe_certificates_request.py` |
| `DescribeCertificatesErrorBody` | `amazon_documentdb/errors/describe_certificates_error.py` |

### client.operations.describe_db_cluster_parameters

- **Route**: `POST /?Action=DescribeDBClusterParameters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_cluster_parameters(body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbClusterParametersErrorBody]`
- **Error**: `DescribeDbClusterParametersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbClusterParametersRequest` | `amazon_documentdb/models/action_describe_db_cluster_parameters_request.py` |
| `ActionDescribeDbClusterParametersRequestDict` | `amazon_documentdb/models/action_describe_db_cluster_parameters_request.py` |
| `DescribeDbClusterParametersErrorBody` | `amazon_documentdb/errors/describe_db_cluster_parameters_error.py` |

### client.operations.describe_db_cluster_snapshot_attributes

- **Route**: `POST /?Action=DescribeDBClusterSnapshotAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_cluster_snapshot_attributes(body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbClusterSnapshotAttributesErrorBody]`
- **Error**: `DescribeDbClusterSnapshotAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbClusterSnapshotAttributesRequest` | `amazon_documentdb/models/action_describe_db_cluster_snapshot_attributes_request.py` |
| `ActionDescribeDbClusterSnapshotAttributesRequestDict` | `amazon_documentdb/models/action_describe_db_cluster_snapshot_attributes_request.py` |
| `DescribeDbClusterSnapshotAttributesErrorBody` | `amazon_documentdb/errors/describe_db_cluster_snapshot_attributes_error.py` |

### client.operations.describe_db_engine_versions

- **Route**: `POST /?Action=DescribeDBEngineVersions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_engine_versions(body: ActionDescribeDbEngineVersionsRequest | ActionDescribeDbEngineVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeDbEngineVersionsRequest` | `amazon_documentdb/models/action_describe_db_engine_versions_request.py` |
| `ActionDescribeDbEngineVersionsRequestDict` | `amazon_documentdb/models/action_describe_db_engine_versions_request.py` |

### client.operations.describe_engine_default_cluster_parameters

- **Route**: `POST /?Action=DescribeEngineDefaultClusterParameters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_engine_default_cluster_parameters(body: ActionDescribeEngineDefaultClusterParametersRequest | ActionDescribeEngineDefaultClusterParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeEngineDefaultClusterParametersRequest` | `amazon_documentdb/models/action_describe_engine_default_cluster_parameters_request.py` |
| `ActionDescribeEngineDefaultClusterParametersRequestDict` | `amazon_documentdb/models/action_describe_engine_default_cluster_parameters_request.py` |

### client.operations.describe_event_categories

- **Route**: `POST /?Action=DescribeEventCategories`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_event_categories(body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeEventCategoriesRequest` | `amazon_documentdb/models/action_describe_event_categories_request.py` |
| `ActionDescribeEventCategoriesRequestDict` | `amazon_documentdb/models/action_describe_event_categories_request.py` |

### client.operations.describe_events

- **Route**: `POST /?Action=DescribeEvents`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_events(body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeEventsRequest` | `amazon_documentdb/models/action_describe_events_request.py` |
| `ActionDescribeEventsRequestDict` | `amazon_documentdb/models/action_describe_events_request.py` |

### client.operations.describe_orderable_db_instance_options

- **Route**: `POST /?Action=DescribeOrderableDBInstanceOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_orderable_db_instance_options(body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeOrderableDbInstanceOptionsRequest` | `amazon_documentdb/models/action_describe_orderable_db_instance_options_request.py` |
| `ActionDescribeOrderableDbInstanceOptionsRequestDict` | `amazon_documentdb/models/action_describe_orderable_db_instance_options_request.py` |

### client.operations.describe_pending_maintenance_actions

- **Route**: `POST /?Action=DescribePendingMaintenanceActions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_pending_maintenance_actions(body: ActionDescribePendingMaintenanceActionsRequest | ActionDescribePendingMaintenanceActionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePendingMaintenanceActionsErrorBody]`
- **Error**: `DescribePendingMaintenanceActionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribePendingMaintenanceActionsRequest` | `amazon_documentdb/models/action_describe_pending_maintenance_actions_request.py` |
| `ActionDescribePendingMaintenanceActionsRequestDict` | `amazon_documentdb/models/action_describe_pending_maintenance_actions_request.py` |
| `DescribePendingMaintenanceActionsErrorBody` | `amazon_documentdb/errors/describe_pending_maintenance_actions_error.py` |

### client.operations.describe_serverless_v2_platform_versions

- **Route**: `POST /?Action=DescribeServerlessV2PlatformVersions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_serverless_v2_platform_versions(body: ActionDescribeServerlessV2PlatformVersionsRequest | ActionDescribeServerlessV2PlatformVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeServerlessV2PlatformVersionsRequest` | `amazon_documentdb/models/action_describe_serverless_v2_platform_versions_request.py` |
| `ActionDescribeServerlessV2PlatformVersionsRequestDict` | `amazon_documentdb/models/action_describe_serverless_v2_platform_versions_request.py` |

### client.operations.failover_db_cluster

- **Route**: `POST /?Action=FailoverDBCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def failover_db_cluster(body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, FailoverDbClusterErrorBody]`
- **Error**: `FailoverDbClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionFailoverDbClusterRequest` | `amazon_documentdb/models/action_failover_db_cluster_request.py` |
| `ActionFailoverDbClusterRequestDict` | `amazon_documentdb/models/action_failover_db_cluster_request.py` |
| `FailoverDbClusterErrorBody` | `amazon_documentdb/errors/failover_db_cluster_error.py` |

### client.operations.failover_global_cluster

- **Route**: `POST /?Action=FailoverGlobalCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def failover_global_cluster(body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, FailoverGlobalClusterErrorBody]`
- **Error**: `FailoverGlobalClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionFailoverGlobalClusterRequest` | `amazon_documentdb/models/action_failover_global_cluster_request.py` |
| `ActionFailoverGlobalClusterRequestDict` | `amazon_documentdb/models/action_failover_global_cluster_request.py` |
| `FailoverGlobalClusterErrorBody` | `amazon_documentdb/errors/failover_global_cluster_error.py` |

### client.operations.get_pending_maintenance_action

- **Route**: `GET /pending-action/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def get_pending_maintenance_action(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `GetPendingMaintenanceActionOutput`
- **Returns (raw)**: `ApiResult[GetPendingMaintenanceActionOutput, GetPendingMaintenanceActionErrorBody]`
- **Error**: `GetPendingMaintenanceActionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPendingMaintenanceActionOutput` | `amazon_documentdb/models/get_pending_maintenance_action_output.py` |
| `GetPendingMaintenanceActionErrorBody` | `amazon_documentdb/errors/get_pending_maintenance_action_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_documentdb/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.operations.list_cluster_snapshots2

- **Route**: `GET /cluster-snapshots`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def list_cluster_snapshots2(*, cluster_arn: str | None = None, next_token: str | None = None, max_results: int | None = None, snapshot_type: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `cluster_arn` — query `clusterArn` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `snapshot_type` — query `snapshotType`
- **Returns (parsed)**: `ListClusterSnapshotsOutput`
- **Returns (raw)**: `ApiResult[ListClusterSnapshotsOutput, ListClusterSnapshots2ErrorBody]`
- **Error**: `ListClusterSnapshots2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListClusterSnapshotsOutput` | `amazon_documentdb/models/list_cluster_snapshots_output.py` |
| `ListClusterSnapshots2ErrorBody` | `amazon_documentdb/errors/list_cluster_snapshots2_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.operations.list_clusters2

- **Route**: `GET /clusters`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def list_clusters2(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListClustersOutput`
- **Returns (raw)**: `ApiResult[ListClustersOutput, ListClusters2ErrorBody]`
- **Error**: `ListClusters2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListClustersOutput` | `amazon_documentdb/models/list_clusters_output.py` |
| `ListClusters2ErrorBody` | `amazon_documentdb/errors/list_clusters2_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.operations.list_pending_maintenance_actions

- **Route**: `GET /pending-actions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def list_pending_maintenance_actions(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListPendingMaintenanceActionsOutput`
- **Returns (raw)**: `ApiResult[ListPendingMaintenanceActionsOutput, ListPendingMaintenanceActionsErrorBody]`
- **Error**: `ListPendingMaintenanceActionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPendingMaintenanceActionsOutput` | `amazon_documentdb/models/list_pending_maintenance_actions_output.py` |
| `ListPendingMaintenanceActionsErrorBody` | `amazon_documentdb/errors/list_pending_maintenance_actions_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.operations.modify_db_cluster_snapshot_attribute

- **Route**: `POST /?Action=ModifyDBClusterSnapshotAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_db_cluster_snapshot_attribute(body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyDbClusterSnapshotAttributeErrorBody]`
- **Error**: `ModifyDbClusterSnapshotAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyDbClusterSnapshotAttributeRequest` | `amazon_documentdb/models/action_modify_db_cluster_snapshot_attribute_request.py` |
| `ActionModifyDbClusterSnapshotAttributeRequestDict` | `amazon_documentdb/models/action_modify_db_cluster_snapshot_attribute_request.py` |
| `ModifyDbClusterSnapshotAttributeErrorBody` | `amazon_documentdb/errors/modify_db_cluster_snapshot_attribute_error.py` |

### client.operations.modify_db_instance

- **Route**: `POST /?Action=ModifyDBInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_db_instance(body: ActionModifyDbInstanceRequest | ActionModifyDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyDbInstanceErrorBody]`
- **Error**: `ModifyDbInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyDbInstanceRequest` | `amazon_documentdb/models/action_modify_db_instance_request.py` |
| `ActionModifyDbInstanceRequestDict` | `amazon_documentdb/models/action_modify_db_instance_request.py` |
| `ModifyDbInstanceErrorBody` | `amazon_documentdb/errors/modify_db_instance_error.py` |

### client.operations.reboot_db_instance

- **Route**: `POST /?Action=RebootDBInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reboot_db_instance(body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebootDbInstanceErrorBody]`
- **Error**: `RebootDbInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRebootDbInstanceRequest` | `amazon_documentdb/models/action_reboot_db_instance_request.py` |
| `ActionRebootDbInstanceRequestDict` | `amazon_documentdb/models/action_reboot_db_instance_request.py` |
| `RebootDbInstanceErrorBody` | `amazon_documentdb/errors/reboot_db_instance_error.py` |

### client.operations.remove_from_global_cluster

- **Route**: `POST /?Action=RemoveFromGlobalCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_from_global_cluster(body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveFromGlobalClusterErrorBody]`
- **Error**: `RemoveFromGlobalClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveFromGlobalClusterRequest` | `amazon_documentdb/models/action_remove_from_global_cluster_request.py` |
| `ActionRemoveFromGlobalClusterRequestDict` | `amazon_documentdb/models/action_remove_from_global_cluster_request.py` |
| `RemoveFromGlobalClusterErrorBody` | `amazon_documentdb/errors/remove_from_global_cluster_error.py` |

### client.operations.remove_source_identifier_from_subscription

- **Route**: `POST /?Action=RemoveSourceIdentifierFromSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_source_identifier_from_subscription(body: ActionRemoveSourceIdentifierFromSubscriptionRequest | ActionRemoveSourceIdentifierFromSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveSourceIdentifierFromSubscriptionErrorBody]`
- **Error**: `RemoveSourceIdentifierFromSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveSourceIdentifierFromSubscriptionRequest` | `amazon_documentdb/models/action_remove_source_identifier_from_subscription_request.py` |
| `ActionRemoveSourceIdentifierFromSubscriptionRequestDict` | `amazon_documentdb/models/action_remove_source_identifier_from_subscription_request.py` |
| `RemoveSourceIdentifierFromSubscriptionErrorBody` | `amazon_documentdb/errors/remove_source_identifier_from_subscription_error.py` |

### client.operations.restore_cluster_from_snapshot

- **Route**: `POST /cluster-snapshot/{snapshotArn}/restore`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def restore_cluster_from_snapshot(snapshot_arn: str, *, body: ClusterSnapshotRestoreRequest | ClusterSnapshotRestoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `snapshot_arn`
- **Params**: `snapshot_arn` — path `snapshotArn` · `body` — JSON body
- **Returns (parsed)**: `RestoreClusterFromSnapshotOutput`
- **Returns (raw)**: `ApiResult[RestoreClusterFromSnapshotOutput, RestoreClusterFromSnapshotErrorBody]`
- **Error**: `RestoreClusterFromSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClusterSnapshotRestoreRequest` | `amazon_documentdb/models/cluster_snapshot_restore_request.py` |
| `ClusterSnapshotRestoreRequestDict` | `amazon_documentdb/models/cluster_snapshot_restore_request.py` |
| `RestoreClusterFromSnapshotOutput` | `amazon_documentdb/models/restore_cluster_from_snapshot_output.py` |
| `RestoreClusterFromSnapshotErrorBody` | `amazon_documentdb/errors/restore_cluster_from_snapshot_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_documentdb/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_documentdb/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.operations.start_cluster

- **Route**: `POST /cluster/{clusterArn}/start`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def start_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cluster_arn`
- **Params**: `cluster_arn` — path `clusterArn`
- **Returns (parsed)**: `StartClusterOutput`
- **Returns (raw)**: `ApiResult[StartClusterOutput, StartClusterErrorBody]`
- **Error**: `StartClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartClusterOutput` | `amazon_documentdb/models/start_cluster_output.py` |
| `StartClusterErrorBody` | `amazon_documentdb/errors/start_cluster_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.operations.stop_cluster

- **Route**: `POST /cluster/{clusterArn}/stop`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def stop_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cluster_arn`
- **Params**: `cluster_arn` — path `clusterArn`
- **Returns (parsed)**: `StopClusterOutput`
- **Returns (raw)**: `ApiResult[StopClusterOutput, StopClusterErrorBody]`
- **Error**: `StopClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopClusterOutput` | `amazon_documentdb/models/stop_cluster_output.py` |
| `StopClusterErrorBody` | `amazon_documentdb/errors/stop_cluster_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.operations.switchover_global_cluster

- **Route**: `POST /?Action=SwitchoverGlobalCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def switchover_global_cluster(body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SwitchoverGlobalClusterErrorBody]`
- **Error**: `SwitchoverGlobalClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSwitchoverGlobalClusterRequest` | `amazon_documentdb/models/action_switchover_global_cluster_request.py` |
| `ActionSwitchoverGlobalClusterRequestDict` | `amazon_documentdb/models/action_switchover_global_cluster_request.py` |
| `SwitchoverGlobalClusterErrorBody` | `amazon_documentdb/errors/switchover_global_cluster_error.py` |

