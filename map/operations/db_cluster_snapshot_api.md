<!-- Generated file — do not edit; regenerated with the SDK. -->

# DbClusterSnapshotApi — operations

Accessor: `client.db_cluster_snapshot_api` · Source: `amazon_documentdb/apis/db_cluster_snapshot_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.db_cluster_snapshot_api.create_db_cluster_snapshot

- **Route**: `POST /?Action=CreateDBClusterSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_db_cluster_snapshot(body: ActionCreateDbClusterSnapshotRequest | ActionCreateDbClusterSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDbClusterSnapshotErrorBody]`
- **Error**: `CreateDbClusterSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateDbClusterSnapshotRequest` | `amazon_documentdb/models/action_create_db_cluster_snapshot_request.py` |
| `ActionCreateDbClusterSnapshotRequestDict` | `amazon_documentdb/models/action_create_db_cluster_snapshot_request.py` |
| `CreateDbClusterSnapshotErrorBody` | `amazon_documentdb/errors/create_db_cluster_snapshot_error.py` |

### client.db_cluster_snapshot_api.delete_db_cluster_snapshot

- **Route**: `POST /?Action=DeleteDBClusterSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_db_cluster_snapshot(body: ActionDeleteDbClusterSnapshotRequest | ActionDeleteDbClusterSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDbClusterSnapshotErrorBody]`
- **Error**: `DeleteDbClusterSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteDbClusterSnapshotRequest` | `amazon_documentdb/models/action_delete_db_cluster_snapshot_request.py` |
| `ActionDeleteDbClusterSnapshotRequestDict` | `amazon_documentdb/models/action_delete_db_cluster_snapshot_request.py` |
| `DeleteDbClusterSnapshotErrorBody` | `amazon_documentdb/errors/delete_db_cluster_snapshot_error.py` |

### client.db_cluster_snapshot_api.describe_db_cluster_snapshots

- **Route**: `POST /?Action=DescribeDBClusterSnapshots`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_cluster_snapshots(body: ActionDescribeDbClusterSnapshotsRequest | ActionDescribeDbClusterSnapshotsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbClusterSnapshotsErrorBody]`
- **Error**: `DescribeDbClusterSnapshotsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbClusterSnapshotsRequest` | `amazon_documentdb/models/action_describe_db_cluster_snapshots_request.py` |
| `ActionDescribeDbClusterSnapshotsRequestDict` | `amazon_documentdb/models/action_describe_db_cluster_snapshots_request.py` |
| `DescribeDbClusterSnapshotsErrorBody` | `amazon_documentdb/errors/describe_db_cluster_snapshots_error.py` |

