<!-- Generated file — do not edit; regenerated with the SDK. -->

# GlobalClusterApi — operations

Accessor: `client.global_cluster_api` · Source: `amazon_documentdb/apis/global_cluster_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.global_cluster_api.create_global_cluster

- **Route**: `POST /?Action=CreateGlobalCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_global_cluster(body: ActionCreateGlobalClusterRequest | ActionCreateGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGlobalClusterErrorBody]`
- **Error**: `CreateGlobalClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateGlobalClusterRequest` | `amazon_documentdb/models/action_create_global_cluster_request.py` |
| `ActionCreateGlobalClusterRequestDict` | `amazon_documentdb/models/action_create_global_cluster_request.py` |
| `CreateGlobalClusterErrorBody` | `amazon_documentdb/errors/create_global_cluster_error.py` |

### client.global_cluster_api.delete_global_cluster

- **Route**: `POST /?Action=DeleteGlobalCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_global_cluster(body: ActionDeleteGlobalClusterRequest | ActionDeleteGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGlobalClusterErrorBody]`
- **Error**: `DeleteGlobalClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteGlobalClusterRequest` | `amazon_documentdb/models/action_delete_global_cluster_request.py` |
| `ActionDeleteGlobalClusterRequestDict` | `amazon_documentdb/models/action_delete_global_cluster_request.py` |
| `DeleteGlobalClusterErrorBody` | `amazon_documentdb/errors/delete_global_cluster_error.py` |

### client.global_cluster_api.describe_global_clusters

- **Route**: `POST /?Action=DescribeGlobalClusters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_global_clusters(body: ActionDescribeGlobalClustersRequest | ActionDescribeGlobalClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGlobalClustersErrorBody]`
- **Error**: `DescribeGlobalClustersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeGlobalClustersRequest` | `amazon_documentdb/models/action_describe_global_clusters_request.py` |
| `ActionDescribeGlobalClustersRequestDict` | `amazon_documentdb/models/action_describe_global_clusters_request.py` |
| `DescribeGlobalClustersErrorBody` | `amazon_documentdb/errors/describe_global_clusters_error.py` |

### client.global_cluster_api.modify_global_cluster

- **Route**: `POST /?Action=ModifyGlobalCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_global_cluster(body: ActionModifyGlobalClusterRequest | ActionModifyGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyGlobalClusterErrorBody]`
- **Error**: `ModifyGlobalClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyGlobalClusterRequest` | `amazon_documentdb/models/action_modify_global_cluster_request.py` |
| `ActionModifyGlobalClusterRequestDict` | `amazon_documentdb/models/action_modify_global_cluster_request.py` |
| `ModifyGlobalClusterErrorBody` | `amazon_documentdb/errors/modify_global_cluster_error.py` |

