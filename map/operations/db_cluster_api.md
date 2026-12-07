<!-- Generated file — do not edit; regenerated with the SDK. -->

# DbClusterApi — operations

Accessor: `client.db_cluster_api` · Source: `amazon_documentdb/apis/db_cluster_api.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.db_cluster_api.create_db_cluster2

- **Route**: `POST /?Action=CreateDBCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_db_cluster2(body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDbCluster2ErrorBody]`
- **Error**: `CreateDbCluster2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateDbClusterRequest` | `amazon_documentdb/models/action_create_db_cluster_request.py` |
| `ActionCreateDbClusterRequestDict` | `amazon_documentdb/models/action_create_db_cluster_request.py` |
| `CreateDbCluster2ErrorBody` | `amazon_documentdb/errors/create_db_cluster2_error.py` |

### client.db_cluster_api.delete_db_cluster2

- **Route**: `POST /?Action=DeleteDBCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_db_cluster2(body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDbCluster2ErrorBody]`
- **Error**: `DeleteDbCluster2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteDbClusterRequest` | `amazon_documentdb/models/action_delete_db_cluster_request.py` |
| `ActionDeleteDbClusterRequestDict` | `amazon_documentdb/models/action_delete_db_cluster_request.py` |
| `DeleteDbCluster2ErrorBody` | `amazon_documentdb/errors/delete_db_cluster2_error.py` |

### client.db_cluster_api.describe_db_clusters2

- **Route**: `POST /?Action=DescribeDBClusters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_clusters2(body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbClusters2ErrorBody]`
- **Error**: `DescribeDbClusters2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbClustersRequest` | `amazon_documentdb/models/action_describe_db_clusters_request.py` |
| `ActionDescribeDbClustersRequestDict` | `amazon_documentdb/models/action_describe_db_clusters_request.py` |
| `DescribeDbClusters2ErrorBody` | `amazon_documentdb/errors/describe_db_clusters2_error.py` |

### client.db_cluster_api.modify_db_cluster

- **Route**: `POST /?Action=ModifyDBCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_db_cluster(body: ActionModifyDbClusterRequest | ActionModifyDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyDbClusterErrorBody]`
- **Error**: `ModifyDbClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyDbClusterRequest` | `amazon_documentdb/models/action_modify_db_cluster_request.py` |
| `ActionModifyDbClusterRequestDict` | `amazon_documentdb/models/action_modify_db_cluster_request.py` |
| `ModifyDbClusterErrorBody` | `amazon_documentdb/errors/modify_db_cluster_error.py` |

### client.db_cluster_api.restore_db_cluster_from_snapshot

- **Route**: `POST /?Action=RestoreDBClusterFromSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_db_cluster_from_snapshot(body: ActionRestoreDbClusterFromSnapshotRequest | ActionRestoreDbClusterFromSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RestoreDbClusterFromSnapshotErrorBody]`
- **Error**: `RestoreDbClusterFromSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRestoreDbClusterFromSnapshotRequest` | `amazon_documentdb/models/action_restore_db_cluster_from_snapshot_request.py` |
| `ActionRestoreDbClusterFromSnapshotRequestDict` | `amazon_documentdb/models/action_restore_db_cluster_from_snapshot_request.py` |
| `RestoreDbClusterFromSnapshotErrorBody` | `amazon_documentdb/errors/restore_db_cluster_from_snapshot_error.py` |

### client.db_cluster_api.restore_db_cluster_to_point_in_time

- **Route**: `POST /?Action=RestoreDBClusterToPointInTime`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_db_cluster_to_point_in_time(body: ActionRestoreDbClusterToPointInTimeRequest | ActionRestoreDbClusterToPointInTimeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RestoreDbClusterToPointInTimeErrorBody]`
- **Error**: `RestoreDbClusterToPointInTimeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRestoreDbClusterToPointInTimeRequest` | `amazon_documentdb/models/action_restore_db_cluster_to_point_in_time_request.py` |
| `ActionRestoreDbClusterToPointInTimeRequestDict` | `amazon_documentdb/models/action_restore_db_cluster_to_point_in_time_request.py` |
| `RestoreDbClusterToPointInTimeErrorBody` | `amazon_documentdb/errors/restore_db_cluster_to_point_in_time_error.py` |

### client.db_cluster_api.start_db_cluster

- **Route**: `POST /?Action=StartDBCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_db_cluster(body: ActionStartDbClusterRequest | ActionStartDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartDbClusterErrorBody]`
- **Error**: `StartDbClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionStartDbClusterRequest` | `amazon_documentdb/models/action_start_db_cluster_request.py` |
| `ActionStartDbClusterRequestDict` | `amazon_documentdb/models/action_start_db_cluster_request.py` |
| `StartDbClusterErrorBody` | `amazon_documentdb/errors/start_db_cluster_error.py` |

### client.db_cluster_api.stop_db_cluster

- **Route**: `POST /?Action=StopDBCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_db_cluster(body: ActionStopDbClusterRequest | ActionStopDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopDbClusterErrorBody]`
- **Error**: `StopDbClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionStopDbClusterRequest` | `amazon_documentdb/models/action_stop_db_cluster_request.py` |
| `ActionStopDbClusterRequestDict` | `amazon_documentdb/models/action_stop_db_cluster_request.py` |
| `StopDbClusterErrorBody` | `amazon_documentdb/errors/stop_db_cluster_error.py` |

