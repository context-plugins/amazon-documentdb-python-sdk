<!-- Generated file — do not edit; regenerated with the SDK. -->

# AmazonDocumentdbApi — operations

Accessor: `client.amazon_documentdb_api` · Source: `amazon_documentdb/apis/amazon_documentdb_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amazon_documentdb_api.create_db_cluster

- **Route**: `POST /?Action=CreateDBCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_db_cluster(body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDbClusterErrorBody]`
- **Error**: `CreateDbClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateDbClusterRequest` | `amazon_documentdb/models/action_create_db_cluster_request.py` |
| `ActionCreateDbClusterRequestDict` | `amazon_documentdb/models/action_create_db_cluster_request.py` |
| `CreateDbClusterErrorBody` | `amazon_documentdb/errors/create_db_cluster_error.py` |

### client.amazon_documentdb_api.create_db_instance

- **Route**: `POST /?Action=CreateDBInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_db_instance(body: ActionCreateDbInstanceRequest | ActionCreateDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDbInstanceErrorBody]`
- **Error**: `CreateDbInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateDbInstanceRequest` | `amazon_documentdb/models/action_create_db_instance_request.py` |
| `ActionCreateDbInstanceRequestDict` | `amazon_documentdb/models/action_create_db_instance_request.py` |
| `CreateDbInstanceErrorBody` | `amazon_documentdb/errors/create_db_instance_error.py` |

### client.amazon_documentdb_api.delete_db_cluster

- **Route**: `POST /?Action=DeleteDBCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_db_cluster(body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDbClusterErrorBody]`
- **Error**: `DeleteDbClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteDbClusterRequest` | `amazon_documentdb/models/action_delete_db_cluster_request.py` |
| `ActionDeleteDbClusterRequestDict` | `amazon_documentdb/models/action_delete_db_cluster_request.py` |
| `DeleteDbClusterErrorBody` | `amazon_documentdb/errors/delete_db_cluster_error.py` |

### client.amazon_documentdb_api.describe_db_clusters

- **Route**: `POST /?Action=DescribeDBClusters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_clusters(body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbClustersErrorBody]`
- **Error**: `DescribeDbClustersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbClustersRequest` | `amazon_documentdb/models/action_describe_db_clusters_request.py` |
| `ActionDescribeDbClustersRequestDict` | `amazon_documentdb/models/action_describe_db_clusters_request.py` |
| `DescribeDbClustersErrorBody` | `amazon_documentdb/errors/describe_db_clusters_error.py` |

### client.amazon_documentdb_api.describe_db_instances

- **Route**: `POST /?Action=DescribeDBInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_instances(body: ActionDescribeDbInstancesRequest | ActionDescribeDbInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbInstancesErrorBody]`
- **Error**: `DescribeDbInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbInstancesRequest` | `amazon_documentdb/models/action_describe_db_instances_request.py` |
| `ActionDescribeDbInstancesRequestDict` | `amazon_documentdb/models/action_describe_db_instances_request.py` |
| `DescribeDbInstancesErrorBody` | `amazon_documentdb/errors/describe_db_instances_error.py` |

