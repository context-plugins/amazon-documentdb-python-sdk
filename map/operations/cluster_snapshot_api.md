<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClusterSnapshotApi — operations

Accessor: `client.cluster_snapshot_api` · Source: `amazon_documentdb/apis/cluster_snapshot_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cluster_snapshot_api.create_cluster_snapshot

- **Route**: `POST /cluster-snapshot`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def create_cluster_snapshot(*, body: ClusterSnapshotRequest | ClusterSnapshotRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateClusterSnapshotOutput`
- **Returns (raw)**: `ApiResult[CreateClusterSnapshotOutput, CreateClusterSnapshotErrorBody]`
- **Error**: `CreateClusterSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClusterSnapshotRequest` | `amazon_documentdb/models/cluster_snapshot_request.py` |
| `ClusterSnapshotRequestDict` | `amazon_documentdb/models/cluster_snapshot_request.py` |
| `CreateClusterSnapshotOutput` | `amazon_documentdb/models/create_cluster_snapshot_output.py` |
| `CreateClusterSnapshotErrorBody` | `amazon_documentdb/errors/create_cluster_snapshot_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_documentdb/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_documentdb/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.cluster_snapshot_api.delete_cluster_snapshot

- **Route**: `DELETE /cluster-snapshot/{snapshotArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def delete_cluster_snapshot(snapshot_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `snapshot_arn`
- **Params**: `snapshot_arn` — path `snapshotArn`
- **Returns (parsed)**: `DeleteClusterSnapshotOutput`
- **Returns (raw)**: `ApiResult[DeleteClusterSnapshotOutput, DeleteClusterSnapshotErrorBody]`
- **Error**: `DeleteClusterSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteClusterSnapshotOutput` | `amazon_documentdb/models/delete_cluster_snapshot_output.py` |
| `DeleteClusterSnapshotErrorBody` | `amazon_documentdb/errors/delete_cluster_snapshot_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_documentdb/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.cluster_snapshot_api.get_cluster_snapshot

- **Route**: `GET /cluster-snapshot/{snapshotArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def get_cluster_snapshot(snapshot_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `snapshot_arn`
- **Params**: `snapshot_arn` — path `snapshotArn`
- **Returns (parsed)**: `GetClusterSnapshotOutput`
- **Returns (raw)**: `ApiResult[GetClusterSnapshotOutput, GetClusterSnapshotErrorBody]`
- **Error**: `GetClusterSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetClusterSnapshotOutput` | `amazon_documentdb/models/get_cluster_snapshot_output.py` |
| `GetClusterSnapshotErrorBody` | `amazon_documentdb/errors/get_cluster_snapshot_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.cluster_snapshot_api.list_cluster_snapshots

- **Route**: `GET /cluster-snapshots`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def list_cluster_snapshots(*, cluster_arn: str | None = None, next_token: str | None = None, max_results: int | None = None, snapshot_type: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `cluster_arn` — query `clusterArn` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `snapshot_type` — query `snapshotType`
- **Returns (parsed)**: `ListClusterSnapshotsOutput`
- **Returns (raw)**: `ApiResult[ListClusterSnapshotsOutput, ListClusterSnapshotsErrorBody]`
- **Error**: `ListClusterSnapshotsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListClusterSnapshotsOutput` | `amazon_documentdb/models/list_cluster_snapshots_output.py` |
| `ListClusterSnapshotsErrorBody` | `amazon_documentdb/errors/list_cluster_snapshots_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

