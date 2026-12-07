<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClusterApi — operations

Accessor: `client.cluster_api` · Source: `amazon_documentdb/apis/cluster_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cluster_api.create_cluster

- **Route**: `POST /cluster`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def create_cluster(*, body: ClusterRequest | ClusterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateClusterOutput`
- **Returns (raw)**: `ApiResult[CreateClusterOutput, CreateClusterErrorBody]`
- **Error**: `CreateClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClusterRequest` | `amazon_documentdb/models/cluster_request.py` |
| `ClusterRequestDict` | `amazon_documentdb/models/cluster_request.py` |
| `CreateClusterOutput` | `amazon_documentdb/models/create_cluster_output.py` |
| `CreateClusterErrorBody` | `amazon_documentdb/errors/create_cluster_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_documentdb/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ConflictException` | `amazon_documentdb/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.cluster_api.delete_cluster

- **Route**: `DELETE /cluster/{clusterArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def delete_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cluster_arn`
- **Params**: `cluster_arn` — path `clusterArn`
- **Returns (parsed)**: `DeleteClusterOutput`
- **Returns (raw)**: `ApiResult[DeleteClusterOutput, DeleteClusterErrorBody]`
- **Error**: `DeleteClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteClusterOutput` | `amazon_documentdb/models/delete_cluster_output.py` |
| `DeleteClusterErrorBody` | `amazon_documentdb/errors/delete_cluster_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_documentdb/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.cluster_api.get_cluster

- **Route**: `GET /cluster/{clusterArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def get_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cluster_arn`
- **Params**: `cluster_arn` — path `clusterArn`
- **Returns (parsed)**: `GetClusterOutput`
- **Returns (raw)**: `ApiResult[GetClusterOutput, GetClusterErrorBody]`
- **Error**: `GetClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetClusterOutput` | `amazon_documentdb/models/get_cluster_output.py` |
| `GetClusterErrorBody` | `amazon_documentdb/errors/get_cluster_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.cluster_api.list_clusters

- **Route**: `GET /clusters`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def list_clusters(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListClustersOutput`
- **Returns (raw)**: `ApiResult[ListClustersOutput, ListClustersErrorBody]`
- **Error**: `ListClustersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListClustersOutput` | `amazon_documentdb/models/list_clusters_output.py` |
| `ListClustersErrorBody` | `amazon_documentdb/errors/list_clusters_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.cluster_api.update_cluster

- **Route**: `PUT /cluster/{clusterArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def update_cluster(cluster_arn: str, *, body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cluster_arn`
- **Params**: `cluster_arn` — path `clusterArn` · `body` — JSON body
- **Returns (parsed)**: `UpdateClusterOutput`
- **Returns (raw)**: `ApiResult[UpdateClusterOutput, UpdateClusterErrorBody]`
- **Error**: `UpdateClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClusterRequestUpdateCluster` | `amazon_documentdb/models/cluster_request_update_cluster.py` |
| `ClusterRequestUpdateClusterDict` | `amazon_documentdb/models/cluster_request_update_cluster.py` |
| `UpdateClusterOutput` | `amazon_documentdb/models/update_cluster_output.py` |
| `UpdateClusterErrorBody` | `amazon_documentdb/errors/update_cluster_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_documentdb/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_documentdb/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

