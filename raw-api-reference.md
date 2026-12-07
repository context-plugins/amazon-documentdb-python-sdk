# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonDocumentdbClient](amazon_documentdb/client.py)

## AmazonDocumentdbApi

> Source: [AmazonDocumentdbApi](amazon_documentdb/apis/amazon_documentdb_api.py)

<details>
<summary><code>def create_db_cluster(body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDbClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Amazon DocumentDB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_documentdb_api.with_raw_response.create_db_cluster(
    ActionCreateDbClusterRequest(db_cluster_identifier="some example string", engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbClusterErrorBody
```

**Async**

```python
result = await async_client.amazon_documentdb_api.with_raw_response.create_db_cluster(
    ActionCreateDbClusterRequest(db_cluster_identifier="some example string", engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateDbClusterRequest](amazon_documentdb/models/action_create_db_cluster_request.py) \| [ActionCreateDbClusterRequestDict](amazon_documentdb/models/action_create_db_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [CreateDbClusterErrorBody](amazon_documentdb/errors/create_db_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDbClusterErrorBody](amazon_documentdb/errors/create_db_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_db_instance(body: ActionCreateDbInstanceRequest | ActionCreateDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDbInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_documentdb_api.with_raw_response.create_db_instance(
    ActionCreateDbInstanceRequest(
        db_instance_identifier="some example string",
        db_instance_class="some example string",
        engine="some example string",
        db_cluster_identifier="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbInstanceErrorBody
```

**Async**

```python
result = await async_client.amazon_documentdb_api.with_raw_response.create_db_instance(
    ActionCreateDbInstanceRequest(
        db_instance_identifier="some example string",
        db_instance_class="some example string",
        engine="some example string",
        db_cluster_identifier="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateDbInstanceRequest](amazon_documentdb/models/action_create_db_instance_request.py) \| [ActionCreateDbInstanceRequestDict](amazon_documentdb/models/action_create_db_instance_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [CreateDbInstanceErrorBody](amazon_documentdb/errors/create_db_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDbInstanceErrorBody](amazon_documentdb/errors/create_db_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_cluster(body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDbClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a previously provisioned cluster. When you delete a cluster, all automated backups for that cluster are deleted and can't be recovered. Manual DB cluster snapshots of the specified cluster are not deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_documentdb_api.with_raw_response.delete_db_cluster(
    ActionDeleteDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbClusterErrorBody
```

**Async**

```python
result = await async_client.amazon_documentdb_api.with_raw_response.delete_db_cluster(
    ActionDeleteDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteDbClusterRequest](amazon_documentdb/models/action_delete_db_cluster_request.py) \| [ActionDeleteDbClusterRequestDict](amazon_documentdb/models/action_delete_db_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DeleteDbClusterErrorBody](amazon_documentdb/errors/delete_db_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDbClusterErrorBody](amazon_documentdb/errors/delete_db_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_clusters(body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbClustersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about provisioned Amazon DocumentDB clusters. This API operation supports pagination. For certain management features such as cluster and instance lifecycle management, Amazon DocumentDB leverages operational technology that is shared with Amazon RDS and Amazon Neptune. Use the filterName=engine,Values=docdb filter parameter to return only Amazon DocumentDB clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_documentdb_api.with_raw_response.describe_db_clusters(ActionDescribeDbClustersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClustersErrorBody
```

**Async**

```python
result = await async_client.amazon_documentdb_api.with_raw_response.describe_db_clusters(
    ActionDescribeDbClustersRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbClustersRequest](amazon_documentdb/models/action_describe_db_clusters_request.py) \| [ActionDescribeDbClustersRequestDict](amazon_documentdb/models/action_describe_db_clusters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribeDbClustersErrorBody](amazon_documentdb/errors/describe_db_clusters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbClustersErrorBody](amazon_documentdb/errors/describe_db_clusters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_instances(body: ActionDescribeDbInstancesRequest | ActionDescribeDbInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about provisioned Amazon DocumentDB instances. This API supports pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_documentdb_api.with_raw_response.describe_db_instances(ActionDescribeDbInstancesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbInstancesErrorBody
```

**Async**

```python
result = await async_client.amazon_documentdb_api.with_raw_response.describe_db_instances(
    ActionDescribeDbInstancesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbInstancesRequest](amazon_documentdb/models/action_describe_db_instances_request.py) \| [ActionDescribeDbInstancesRequestDict](amazon_documentdb/models/action_describe_db_instances_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribeDbInstancesErrorBody](amazon_documentdb/errors/describe_db_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbInstancesErrorBody](amazon_documentdb/errors/describe_db_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ClusterApi

> Source: [ClusterApi](amazon_documentdb/apis/cluster_api.py)

<details>
<summary><code>def create_cluster(*, body: ClusterRequest | ClusterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateClusterOutput, CreateClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Amazon DocumentDB elastic cluster and returns its cluster structure.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.create_cluster()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClusterErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.create_cluster()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ClusterRequest](amazon_documentdb/models/cluster_request.py) \| [ClusterRequestDict](amazon_documentdb/models/cluster_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[CreateClusterOutput](amazon_documentdb/models/create_cluster_output.py), [CreateClusterErrorBody](amazon_documentdb/errors/create_cluster_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateClusterOutput](amazon_documentdb/models/create_cluster_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateClusterErrorBody](amazon_documentdb/errors/create_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_documentdb/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_documentdb/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteClusterOutput, DeleteClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an elastic cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.delete_cluster("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClusterErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.delete_cluster("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cluster_arn</code> | <code>str</code> | The ARN identifier of the elastic cluster that is to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[DeleteClusterOutput](amazon_documentdb/models/delete_cluster_output.py), [DeleteClusterErrorBody](amazon_documentdb/errors/delete_cluster_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteClusterOutput](amazon_documentdb/models/delete_cluster_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteClusterErrorBody](amazon_documentdb/errors/delete_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_documentdb/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetClusterOutput, GetClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific elastic cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.get_cluster("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClusterErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.get_cluster("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cluster_arn</code> | <code>str</code> | The ARN identifier of the elastic cluster. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[GetClusterOutput](amazon_documentdb/models/get_cluster_output.py), [GetClusterErrorBody](amazon_documentdb/errors/get_cluster_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetClusterOutput](amazon_documentdb/models/get_cluster_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetClusterErrorBody](amazon_documentdb/errors/get_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_clusters(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListClustersOutput, ListClustersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about provisioned Amazon DocumentDB elastic clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.list_clusters()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClustersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClustersErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.list_clusters()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClustersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond this token, up to the value specified by max-results. If there is no more data in the responce, the nextToken will not be returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of elastic cluster snapshot results to receive in the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[ListClustersOutput](amazon_documentdb/models/list_clusters_output.py), [ListClustersErrorBody](amazon_documentdb/errors/list_clusters_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListClustersOutput](amazon_documentdb/models/list_clusters_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListClustersErrorBody](amazon_documentdb/errors/list_clusters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_cluster(cluster_arn: str, *, body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateClusterOutput, UpdateClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an elastic cluster. This includes updating admin-username/password, upgrading the API version, and setting up a backup window and maintenance window

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.update_cluster("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClusterErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.update_cluster("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cluster_arn</code> | <code>str</code> | The ARN identifier of the elastic cluster. |
| <code>body</code> | <code>[ClusterRequestUpdateCluster](amazon_documentdb/models/cluster_request_update_cluster.py) \| [ClusterRequestUpdateClusterDict](amazon_documentdb/models/cluster_request_update_cluster.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[UpdateClusterOutput](amazon_documentdb/models/update_cluster_output.py), [UpdateClusterErrorBody](amazon_documentdb/errors/update_cluster_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateClusterOutput](amazon_documentdb/models/update_cluster_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateClusterErrorBody](amazon_documentdb/errors/update_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_documentdb/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ClusterSnapshotApi

> Source: [ClusterSnapshotApi](amazon_documentdb/apis/cluster_snapshot_api.py)

<details>
<summary><code>def create_cluster_snapshot(*, body: ClusterSnapshotRequest | ClusterSnapshotRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateClusterSnapshotOutput, CreateClusterSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a snapshot of an elastic cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_snapshot_api.with_raw_response.create_cluster_snapshot()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClusterSnapshotErrorBody
```

**Async**

```python
result = await async_client.cluster_snapshot_api.with_raw_response.create_cluster_snapshot()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClusterSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ClusterSnapshotRequest](amazon_documentdb/models/cluster_snapshot_request.py) \| [ClusterSnapshotRequestDict](amazon_documentdb/models/cluster_snapshot_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[CreateClusterSnapshotOutput](amazon_documentdb/models/create_cluster_snapshot_output.py), [CreateClusterSnapshotErrorBody](amazon_documentdb/errors/create_cluster_snapshot_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateClusterSnapshotOutput](amazon_documentdb/models/create_cluster_snapshot_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateClusterSnapshotErrorBody](amazon_documentdb/errors/create_cluster_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_documentdb/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_documentdb/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cluster_snapshot(snapshot_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteClusterSnapshotOutput, DeleteClusterSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an elastic cluster snapshot.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_snapshot_api.with_raw_response.delete_cluster_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClusterSnapshotErrorBody
```

**Async**

```python
result = await async_client.cluster_snapshot_api.with_raw_response.delete_cluster_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClusterSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>snapshot_arn</code> | <code>str</code> | The ARN identifier of the elastic cluster snapshot that is to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[DeleteClusterSnapshotOutput](amazon_documentdb/models/delete_cluster_snapshot_output.py), [DeleteClusterSnapshotErrorBody](amazon_documentdb/errors/delete_cluster_snapshot_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteClusterSnapshotOutput](amazon_documentdb/models/delete_cluster_snapshot_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteClusterSnapshotErrorBody](amazon_documentdb/errors/delete_cluster_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_documentdb/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cluster_snapshot(snapshot_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetClusterSnapshotOutput, GetClusterSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific elastic cluster snapshot

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_snapshot_api.with_raw_response.get_cluster_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClusterSnapshotErrorBody
```

**Async**

```python
result = await async_client.cluster_snapshot_api.with_raw_response.get_cluster_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClusterSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>snapshot_arn</code> | <code>str</code> | The ARN identifier of the elastic cluster snapshot. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[GetClusterSnapshotOutput](amazon_documentdb/models/get_cluster_snapshot_output.py), [GetClusterSnapshotErrorBody](amazon_documentdb/errors/get_cluster_snapshot_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetClusterSnapshotOutput](amazon_documentdb/models/get_cluster_snapshot_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetClusterSnapshotErrorBody](amazon_documentdb/errors/get_cluster_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_cluster_snapshots(*, cluster_arn: str | None = None, next_token: str | None = None, max_results: int | None = None, snapshot_type: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListClusterSnapshotsOutput, ListClusterSnapshotsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about snapshots for a specified elastic cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_snapshot_api.with_raw_response.list_cluster_snapshots()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClusterSnapshotsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClusterSnapshotsErrorBody
```

**Async**

```python
result = await async_client.cluster_snapshot_api.with_raw_response.list_cluster_snapshots()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClusterSnapshotsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClusterSnapshotsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cluster_arn</code> | <code>str \| None</code> | The ARN identifier of the elastic cluster.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond this token, up to the value specified by max-results. If there is no more data in the responce, the nextToken will not be returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of elastic cluster snapshot results to receive in the response.<br>**Default**: <code>None</code> |
| <code>snapshot_type</code> | <code>str \| None</code> | The type of cluster snapshots to be returned. You can specify one of the following values: automated - Return all cluster snapshots that Amazon DocumentDB has automatically created for your Amazon Web Services account. manual - Return all cluster snapshots that you have manually created for your Amazon Web Services account.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[ListClusterSnapshotsOutput](amazon_documentdb/models/list_cluster_snapshots_output.py), [ListClusterSnapshotsErrorBody](amazon_documentdb/errors/list_cluster_snapshots_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListClusterSnapshotsOutput](amazon_documentdb/models/list_cluster_snapshots_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListClusterSnapshotsErrorBody](amazon_documentdb/errors/list_cluster_snapshots_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DbClusterApi

> Source: [DbClusterApi](amazon_documentdb/apis/db_cluster_api.py)

<details>
<summary><code>def create_db_cluster2(body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDbCluster2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Amazon DocumentDB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_api.with_raw_response.create_db_cluster2(
    ActionCreateDbClusterRequest(db_cluster_identifier="some example string", engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbCluster2ErrorBody
```

**Async**

```python
result = await async_client.db_cluster_api.with_raw_response.create_db_cluster2(
    ActionCreateDbClusterRequest(db_cluster_identifier="some example string", engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbCluster2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateDbClusterRequest](amazon_documentdb/models/action_create_db_cluster_request.py) \| [ActionCreateDbClusterRequestDict](amazon_documentdb/models/action_create_db_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [CreateDbCluster2ErrorBody](amazon_documentdb/errors/create_db_cluster2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDbCluster2ErrorBody](amazon_documentdb/errors/create_db_cluster2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_cluster2(body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDbCluster2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a previously provisioned cluster. When you delete a cluster, all automated backups for that cluster are deleted and can't be recovered. Manual DB cluster snapshots of the specified cluster are not deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_api.with_raw_response.delete_db_cluster2(
    ActionDeleteDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbCluster2ErrorBody
```

**Async**

```python
result = await async_client.db_cluster_api.with_raw_response.delete_db_cluster2(
    ActionDeleteDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbCluster2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteDbClusterRequest](amazon_documentdb/models/action_delete_db_cluster_request.py) \| [ActionDeleteDbClusterRequestDict](amazon_documentdb/models/action_delete_db_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DeleteDbCluster2ErrorBody](amazon_documentdb/errors/delete_db_cluster2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDbCluster2ErrorBody](amazon_documentdb/errors/delete_db_cluster2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_clusters2(body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbClusters2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about provisioned Amazon DocumentDB clusters. This API operation supports pagination. For certain management features such as cluster and instance lifecycle management, Amazon DocumentDB leverages operational technology that is shared with Amazon RDS and Amazon Neptune. Use the filterName=engine,Values=docdb filter parameter to return only Amazon DocumentDB clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_api.with_raw_response.describe_db_clusters2(ActionDescribeDbClustersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusters2ErrorBody
```

**Async**

```python
result = await async_client.db_cluster_api.with_raw_response.describe_db_clusters2(ActionDescribeDbClustersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusters2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbClustersRequest](amazon_documentdb/models/action_describe_db_clusters_request.py) \| [ActionDescribeDbClustersRequestDict](amazon_documentdb/models/action_describe_db_clusters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribeDbClusters2ErrorBody](amazon_documentdb/errors/describe_db_clusters2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbClusters2ErrorBody](amazon_documentdb/errors/describe_db_clusters2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_db_cluster(body: ActionModifyDbClusterRequest | ActionModifyDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDbClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies a setting for an Amazon DocumentDB cluster. You can change one or more database configuration parameters by specifying these parameters and the new values in the request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_api.with_raw_response.modify_db_cluster(
    ActionModifyDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterErrorBody
```

**Async**

```python
result = await async_client.db_cluster_api.with_raw_response.modify_db_cluster(
    ActionModifyDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyDbClusterRequest](amazon_documentdb/models/action_modify_db_cluster_request.py) \| [ActionModifyDbClusterRequestDict](amazon_documentdb/models/action_modify_db_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [ModifyDbClusterErrorBody](amazon_documentdb/errors/modify_db_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDbClusterErrorBody](amazon_documentdb/errors/modify_db_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_db_cluster_from_snapshot(body: ActionRestoreDbClusterFromSnapshotRequest | ActionRestoreDbClusterFromSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RestoreDbClusterFromSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new cluster from a snapshot or cluster snapshot. If a snapshot is specified, the target cluster is created from the source DB snapshot with a default configuration and default security group. If a cluster snapshot is specified, the target cluster is created from the source cluster restore point with the same configuration as the original source DB cluster, except that the new cluster is created with the default security group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_api.with_raw_response.restore_db_cluster_from_snapshot(
    ActionRestoreDbClusterFromSnapshotRequest(
        db_cluster_identifier="some example string",
        snapshot_identifier="some example string",
        engine="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreDbClusterFromSnapshotErrorBody
```

**Async**

```python
result = await async_client.db_cluster_api.with_raw_response.restore_db_cluster_from_snapshot(
    ActionRestoreDbClusterFromSnapshotRequest(
        db_cluster_identifier="some example string",
        snapshot_identifier="some example string",
        engine="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreDbClusterFromSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRestoreDbClusterFromSnapshotRequest](amazon_documentdb/models/action_restore_db_cluster_from_snapshot_request.py) \| [ActionRestoreDbClusterFromSnapshotRequestDict](amazon_documentdb/models/action_restore_db_cluster_from_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RestoreDbClusterFromSnapshotErrorBody](amazon_documentdb/errors/restore_db_cluster_from_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RestoreDbClusterFromSnapshotErrorBody](amazon_documentdb/errors/restore_db_cluster_from_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_db_cluster_to_point_in_time(body: ActionRestoreDbClusterToPointInTimeRequest | ActionRestoreDbClusterToPointInTimeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RestoreDbClusterToPointInTimeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restores a cluster to an arbitrary point in time. Users can restore to any point in time before LatestRestorableTime for up to BackupRetentionPeriod days. The target cluster is created from the source cluster with the same configuration as the original cluster, except that the new cluster is created with the default security group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_api.with_raw_response.restore_db_cluster_to_point_in_time(
    ActionRestoreDbClusterToPointInTimeRequest(
        db_cluster_identifier="some example string", source_db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreDbClusterToPointInTimeErrorBody
```

**Async**

```python
result = await async_client.db_cluster_api.with_raw_response.restore_db_cluster_to_point_in_time(
    ActionRestoreDbClusterToPointInTimeRequest(
        db_cluster_identifier="some example string", source_db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreDbClusterToPointInTimeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRestoreDbClusterToPointInTimeRequest](amazon_documentdb/models/action_restore_db_cluster_to_point_in_time_request.py) \| [ActionRestoreDbClusterToPointInTimeRequestDict](amazon_documentdb/models/action_restore_db_cluster_to_point_in_time_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RestoreDbClusterToPointInTimeErrorBody](amazon_documentdb/errors/restore_db_cluster_to_point_in_time_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RestoreDbClusterToPointInTimeErrorBody](amazon_documentdb/errors/restore_db_cluster_to_point_in_time_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_db_cluster(body: ActionStartDbClusterRequest | ActionStartDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartDbClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restarts the stopped cluster that is specified by DBClusterIdentifier. For more information, see Stopping and Starting an Amazon DocumentDB Cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_api.with_raw_response.start_db_cluster(
    ActionStartDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDbClusterErrorBody
```

**Async**

```python
result = await async_client.db_cluster_api.with_raw_response.start_db_cluster(
    ActionStartDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDbClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionStartDbClusterRequest](amazon_documentdb/models/action_start_db_cluster_request.py) \| [ActionStartDbClusterRequestDict](amazon_documentdb/models/action_start_db_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [StartDbClusterErrorBody](amazon_documentdb/errors/start_db_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartDbClusterErrorBody](amazon_documentdb/errors/start_db_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_db_cluster(body: ActionStopDbClusterRequest | ActionStopDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopDbClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the running cluster that is specified by DBClusterIdentifier. The cluster must be in the available state. For more information, see Stopping and Starting an Amazon DocumentDB Cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_api.with_raw_response.stop_db_cluster(
    ActionStopDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDbClusterErrorBody
```

**Async**

```python
result = await async_client.db_cluster_api.with_raw_response.stop_db_cluster(
    ActionStopDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDbClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionStopDbClusterRequest](amazon_documentdb/models/action_stop_db_cluster_request.py) \| [ActionStopDbClusterRequestDict](amazon_documentdb/models/action_stop_db_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [StopDbClusterErrorBody](amazon_documentdb/errors/stop_db_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopDbClusterErrorBody](amazon_documentdb/errors/stop_db_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DbClusterParameterGroupApi

> Source: [DbClusterParameterGroupApi](amazon_documentdb/apis/db_cluster_parameter_group_api.py)

<details>
<summary><code>def create_db_cluster_parameter_group(body: ActionCreateDbClusterParameterGroupRequest | ActionCreateDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDbClusterParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new cluster parameter group. Parameters in a cluster parameter group apply to all of the instances in a cluster. A cluster parameter group is initially created with the default parameters for the database engine used by instances in the cluster. In Amazon DocumentDB, you cannot make modifications directly to the default.docdb3.6 cluster parameter group. If your Amazon DocumentDB cluster is using the default cluster parameter group and you want to modify a value in it, you must first create a new parameter group or copy an existing parameter group, modify it, and then apply the modified parameter group to your cluster. For the new cluster parameter group and associated settings to take effect, you must then reboot the instances in the cluster without failover. For more information, see Modifying Amazon DocumentDB Cluster Parameter Groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_group_api.with_raw_response.create_db_cluster_parameter_group(
    ActionCreateDbClusterParameterGroupRequest(
        db_cluster_parameter_group_name="some example string",
        db_parameter_group_family="some example string",
        description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbClusterParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_cluster_parameter_group_api.with_raw_response.create_db_cluster_parameter_group(
    ActionCreateDbClusterParameterGroupRequest(
        db_cluster_parameter_group_name="some example string",
        db_parameter_group_family="some example string",
        description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbClusterParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateDbClusterParameterGroupRequest](amazon_documentdb/models/action_create_db_cluster_parameter_group_request.py) \| [ActionCreateDbClusterParameterGroupRequestDict](amazon_documentdb/models/action_create_db_cluster_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [CreateDbClusterParameterGroupErrorBody](amazon_documentdb/errors/create_db_cluster_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDbClusterParameterGroupErrorBody](amazon_documentdb/errors/create_db_cluster_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_cluster_parameter_group(body: ActionDeleteDbClusterParameterGroupRequest | ActionDeleteDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDbClusterParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified cluster parameter group. The cluster parameter group to be deleted can't be associated with any clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_group_api.with_raw_response.delete_db_cluster_parameter_group(
    ActionDeleteDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbClusterParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_cluster_parameter_group_api.with_raw_response.delete_db_cluster_parameter_group(
    ActionDeleteDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbClusterParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteDbClusterParameterGroupRequest](amazon_documentdb/models/action_delete_db_cluster_parameter_group_request.py) \| [ActionDeleteDbClusterParameterGroupRequestDict](amazon_documentdb/models/action_delete_db_cluster_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DeleteDbClusterParameterGroupErrorBody](amazon_documentdb/errors/delete_db_cluster_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDbClusterParameterGroupErrorBody](amazon_documentdb/errors/delete_db_cluster_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_cluster_parameter_groups(body: ActionDescribeDbClusterParameterGroupsRequest | ActionDescribeDbClusterParameterGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbClusterParameterGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of DBClusterParameterGroup descriptions. If a DBClusterParameterGroupName parameter is specified, the list contains only the description of the specified cluster parameter group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_group_api.with_raw_response.describe_db_cluster_parameter_groups(
    ActionDescribeDbClusterParameterGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterParameterGroupsErrorBody
```

**Async**

```python
result = await async_client.db_cluster_parameter_group_api.with_raw_response.describe_db_cluster_parameter_groups(
    ActionDescribeDbClusterParameterGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterParameterGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbClusterParameterGroupsRequest](amazon_documentdb/models/action_describe_db_cluster_parameter_groups_request.py) \| [ActionDescribeDbClusterParameterGroupsRequestDict](amazon_documentdb/models/action_describe_db_cluster_parameter_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribeDbClusterParameterGroupsErrorBody](amazon_documentdb/errors/describe_db_cluster_parameter_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbClusterParameterGroupsErrorBody](amazon_documentdb/errors/describe_db_cluster_parameter_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_db_cluster_parameter_group(body: ActionModifyDbClusterParameterGroupRequest | ActionModifyDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDbClusterParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the parameters of a cluster parameter group. To modify more than one parameter, submit a list of the following: ParameterName, ParameterValue, and ApplyMethod. A maximum of 20 parameters can be modified in a single request. Changes to dynamic parameters are applied immediately. Changes to static parameters require a reboot or maintenance window before the change can take effect. After you create a cluster parameter group, you should wait at least 5 minutes before creating your first cluster that uses that cluster parameter group as the default parameter group. This allows Amazon DocumentDB to fully complete the create action before the parameter group is used as the default for a new cluster. This step is especially important for parameters that are critical when creating the default database for a cluster, such as the character set for the default database defined by the character_set_database parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_group_api.with_raw_response.modify_db_cluster_parameter_group(
    ActionModifyDbClusterParameterGroupRequest(
        db_cluster_parameter_group_name="some example string", parameters=[Parameter()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_cluster_parameter_group_api.with_raw_response.modify_db_cluster_parameter_group(
    ActionModifyDbClusterParameterGroupRequest(
        db_cluster_parameter_group_name="some example string", parameters=[Parameter()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyDbClusterParameterGroupRequest](amazon_documentdb/models/action_modify_db_cluster_parameter_group_request.py) \| [ActionModifyDbClusterParameterGroupRequestDict](amazon_documentdb/models/action_modify_db_cluster_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [ModifyDbClusterParameterGroupErrorBody](amazon_documentdb/errors/modify_db_cluster_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDbClusterParameterGroupErrorBody](amazon_documentdb/errors/modify_db_cluster_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_db_cluster_parameter_group(body: ActionResetDbClusterParameterGroupRequest | ActionResetDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResetDbClusterParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the parameters of a cluster parameter group to the default value. To reset specific parameters, submit a list of the following: ParameterName and ApplyMethod. To reset the entire cluster parameter group, specify the DBClusterParameterGroupName and ResetAllParameters parameters. When you reset the entire group, dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the next DB instance reboot.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_group_api.with_raw_response.reset_db_cluster_parameter_group(
    ActionResetDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetDbClusterParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_cluster_parameter_group_api.with_raw_response.reset_db_cluster_parameter_group(
    ActionResetDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetDbClusterParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionResetDbClusterParameterGroupRequest](amazon_documentdb/models/action_reset_db_cluster_parameter_group_request.py) \| [ActionResetDbClusterParameterGroupRequestDict](amazon_documentdb/models/action_reset_db_cluster_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [ResetDbClusterParameterGroupErrorBody](amazon_documentdb/errors/reset_db_cluster_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResetDbClusterParameterGroupErrorBody](amazon_documentdb/errors/reset_db_cluster_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DbClusterSnapshotApi

> Source: [DbClusterSnapshotApi](amazon_documentdb/apis/db_cluster_snapshot_api.py)

<details>
<summary><code>def create_db_cluster_snapshot(body: ActionCreateDbClusterSnapshotRequest | ActionCreateDbClusterSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDbClusterSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a snapshot of a cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_snapshot_api.with_raw_response.create_db_cluster_snapshot(
    ActionCreateDbClusterSnapshotRequest(
        db_cluster_snapshot_identifier="some example string", db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbClusterSnapshotErrorBody
```

**Async**

```python
result = await async_client.db_cluster_snapshot_api.with_raw_response.create_db_cluster_snapshot(
    ActionCreateDbClusterSnapshotRequest(
        db_cluster_snapshot_identifier="some example string", db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbClusterSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateDbClusterSnapshotRequest](amazon_documentdb/models/action_create_db_cluster_snapshot_request.py) \| [ActionCreateDbClusterSnapshotRequestDict](amazon_documentdb/models/action_create_db_cluster_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [CreateDbClusterSnapshotErrorBody](amazon_documentdb/errors/create_db_cluster_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDbClusterSnapshotErrorBody](amazon_documentdb/errors/create_db_cluster_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_cluster_snapshot(body: ActionDeleteDbClusterSnapshotRequest | ActionDeleteDbClusterSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDbClusterSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a cluster snapshot. If the snapshot is being copied, the copy operation is terminated. The cluster snapshot must be in the available state to be deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_snapshot_api.with_raw_response.delete_db_cluster_snapshot(
    ActionDeleteDbClusterSnapshotRequest(db_cluster_snapshot_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbClusterSnapshotErrorBody
```

**Async**

```python
result = await async_client.db_cluster_snapshot_api.with_raw_response.delete_db_cluster_snapshot(
    ActionDeleteDbClusterSnapshotRequest(db_cluster_snapshot_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbClusterSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteDbClusterSnapshotRequest](amazon_documentdb/models/action_delete_db_cluster_snapshot_request.py) \| [ActionDeleteDbClusterSnapshotRequestDict](amazon_documentdb/models/action_delete_db_cluster_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DeleteDbClusterSnapshotErrorBody](amazon_documentdb/errors/delete_db_cluster_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDbClusterSnapshotErrorBody](amazon_documentdb/errors/delete_db_cluster_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_cluster_snapshots(body: ActionDescribeDbClusterSnapshotsRequest | ActionDescribeDbClusterSnapshotsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbClusterSnapshotsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about cluster snapshots. This API operation supports pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_snapshot_api.with_raw_response.describe_db_cluster_snapshots(
    ActionDescribeDbClusterSnapshotsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterSnapshotsErrorBody
```

**Async**

```python
result = await async_client.db_cluster_snapshot_api.with_raw_response.describe_db_cluster_snapshots(
    ActionDescribeDbClusterSnapshotsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterSnapshotsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbClusterSnapshotsRequest](amazon_documentdb/models/action_describe_db_cluster_snapshots_request.py) \| [ActionDescribeDbClusterSnapshotsRequestDict](amazon_documentdb/models/action_describe_db_cluster_snapshots_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribeDbClusterSnapshotsErrorBody](amazon_documentdb/errors/describe_db_cluster_snapshots_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbClusterSnapshotsErrorBody](amazon_documentdb/errors/describe_db_cluster_snapshots_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DbSubnetGroupApi

> Source: [DbSubnetGroupApi](amazon_documentdb/apis/db_subnet_group_api.py)

<details>
<summary><code>def create_db_subnet_group(body: ActionCreateDbSubnetGroupRequest | ActionCreateDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDbSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new subnet group. subnet groups must contain at least one subnet in at least two Availability Zones in the Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_subnet_group_api.with_raw_response.create_db_subnet_group(
    ActionCreateDbSubnetGroupRequest(
        db_subnet_group_name="some example string",
        db_subnet_group_description="some example string",
        subnet_ids=["some example string"],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.db_subnet_group_api.with_raw_response.create_db_subnet_group(
    ActionCreateDbSubnetGroupRequest(
        db_subnet_group_name="some example string",
        db_subnet_group_description="some example string",
        subnet_ids=["some example string"],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateDbSubnetGroupRequest](amazon_documentdb/models/action_create_db_subnet_group_request.py) \| [ActionCreateDbSubnetGroupRequestDict](amazon_documentdb/models/action_create_db_subnet_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [CreateDbSubnetGroupErrorBody](amazon_documentdb/errors/create_db_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDbSubnetGroupErrorBody](amazon_documentdb/errors/create_db_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_subnet_group(body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDbSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a subnet group. The specified database subnet group must not be associated with any DB instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_subnet_group_api.with_raw_response.delete_db_subnet_group(
    ActionDeleteDbSubnetGroupRequest(db_subnet_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.db_subnet_group_api.with_raw_response.delete_db_subnet_group(
    ActionDeleteDbSubnetGroupRequest(db_subnet_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteDbSubnetGroupRequest](amazon_documentdb/models/action_delete_db_subnet_group_request.py) \| [ActionDeleteDbSubnetGroupRequestDict](amazon_documentdb/models/action_delete_db_subnet_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DeleteDbSubnetGroupErrorBody](amazon_documentdb/errors/delete_db_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDbSubnetGroupErrorBody](amazon_documentdb/errors/delete_db_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_subnet_groups(body: ActionDescribeDbSubnetGroupsRequest | ActionDescribeDbSubnetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbSubnetGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of DBSubnetGroup descriptions. If a DBSubnetGroupName is specified, the list will contain only the descriptions of the specified DBSubnetGroup.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_subnet_group_api.with_raw_response.describe_db_subnet_groups(ActionDescribeDbSubnetGroupsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbSubnetGroupsErrorBody
```

**Async**

```python
result = await async_client.db_subnet_group_api.with_raw_response.describe_db_subnet_groups(
    ActionDescribeDbSubnetGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbSubnetGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbSubnetGroupsRequest](amazon_documentdb/models/action_describe_db_subnet_groups_request.py) \| [ActionDescribeDbSubnetGroupsRequestDict](amazon_documentdb/models/action_describe_db_subnet_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribeDbSubnetGroupsErrorBody](amazon_documentdb/errors/describe_db_subnet_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbSubnetGroupsErrorBody](amazon_documentdb/errors/describe_db_subnet_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_db_subnet_group(body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDbSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an existing subnet group. subnet groups must contain at least one subnet in at least two Availability Zones in the Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_subnet_group_api.with_raw_response.modify_db_subnet_group(
    ActionModifyDbSubnetGroupRequest(db_subnet_group_name="some example string", subnet_ids=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.db_subnet_group_api.with_raw_response.modify_db_subnet_group(
    ActionModifyDbSubnetGroupRequest(db_subnet_group_name="some example string", subnet_ids=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyDbSubnetGroupRequest](amazon_documentdb/models/action_modify_db_subnet_group_request.py) \| [ActionModifyDbSubnetGroupRequestDict](amazon_documentdb/models/action_modify_db_subnet_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [ModifyDbSubnetGroupErrorBody](amazon_documentdb/errors/modify_db_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDbSubnetGroupErrorBody](amazon_documentdb/errors/modify_db_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EventSubscriptionApi

> Source: [EventSubscriptionApi](amazon_documentdb/apis/event_subscription_api.py)

<details>
<summary><code>def create_event_subscription(body: ActionCreateEventSubscriptionRequest | ActionCreateEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateEventSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon DocumentDB event notification subscription. This action requires a topic Amazon Resource Name (ARN) created by using the Amazon DocumentDB console, the Amazon SNS console, or the Amazon SNS API. To obtain an ARN with Amazon SNS, you must create a topic in Amazon SNS and subscribe to the topic. The ARN is displayed in the Amazon SNS console. You can specify the type of source (SourceType) that you want to be notified of. You can also provide a list of Amazon DocumentDB sources (SourceIds) that trigger the events, and you can provide a list of event categories (EventCategories) for events that you want to be notified of. For example, you can specify SourceType = db-instance, SourceIds = mydbinstance1, mydbinstance2 and EventCategories = Availability, Backup. If you specify both the SourceType and SourceIds (such as SourceType = db-instance and SourceIdentifier = myDBInstance1), you are notified of all the db-instance events for the specified source. If you specify a SourceType but do not specify a SourceIdentifier, you receive notice of the events for that source type for all your Amazon DocumentDB sources. If you do not specify either the SourceType or the SourceId

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_subscription_api.with_raw_response.create_event_subscription(
    ActionCreateEventSubscriptionRequest(subscription_name="some example string", sns_topic_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventSubscriptionErrorBody
```

**Async**

```python
result = await async_client.event_subscription_api.with_raw_response.create_event_subscription(
    ActionCreateEventSubscriptionRequest(subscription_name="some example string", sns_topic_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateEventSubscriptionRequest](amazon_documentdb/models/action_create_event_subscription_request.py) \| [ActionCreateEventSubscriptionRequestDict](amazon_documentdb/models/action_create_event_subscription_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [CreateEventSubscriptionErrorBody](amazon_documentdb/errors/create_event_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateEventSubscriptionErrorBody](amazon_documentdb/errors/create_event_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_event_subscription(body: ActionDeleteEventSubscriptionRequest | ActionDeleteEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEventSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Amazon DocumentDB event notification subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_subscription_api.with_raw_response.delete_event_subscription(
    ActionDeleteEventSubscriptionRequest(subscription_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventSubscriptionErrorBody
```

**Async**

```python
result = await async_client.event_subscription_api.with_raw_response.delete_event_subscription(
    ActionDeleteEventSubscriptionRequest(subscription_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteEventSubscriptionRequest](amazon_documentdb/models/action_delete_event_subscription_request.py) \| [ActionDeleteEventSubscriptionRequestDict](amazon_documentdb/models/action_delete_event_subscription_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DeleteEventSubscriptionErrorBody](amazon_documentdb/errors/delete_event_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEventSubscriptionErrorBody](amazon_documentdb/errors/delete_event_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_subscriptions(body: ActionDescribeEventSubscriptionsRequest | ActionDescribeEventSubscriptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventSubscriptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the subscription descriptions for a customer account. The description for a subscription includes SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status. If you specify a SubscriptionName, lists the description for that subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_subscription_api.with_raw_response.describe_event_subscriptions(
    ActionDescribeEventSubscriptionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventSubscriptionsErrorBody
```

**Async**

```python
result = await async_client.event_subscription_api.with_raw_response.describe_event_subscriptions(
    ActionDescribeEventSubscriptionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventSubscriptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeEventSubscriptionsRequest](amazon_documentdb/models/action_describe_event_subscriptions_request.py) \| [ActionDescribeEventSubscriptionsRequestDict](amazon_documentdb/models/action_describe_event_subscriptions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribeEventSubscriptionsErrorBody](amazon_documentdb/errors/describe_event_subscriptions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventSubscriptionsErrorBody](amazon_documentdb/errors/describe_event_subscriptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_event_subscription(body: ActionModifyEventSubscriptionRequest | ActionModifyEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyEventSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an existing Amazon DocumentDB event notification subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_subscription_api.with_raw_response.modify_event_subscription(
    ActionModifyEventSubscriptionRequest(subscription_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyEventSubscriptionErrorBody
```

**Async**

```python
result = await async_client.event_subscription_api.with_raw_response.modify_event_subscription(
    ActionModifyEventSubscriptionRequest(subscription_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyEventSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyEventSubscriptionRequest](amazon_documentdb/models/action_modify_event_subscription_request.py) \| [ActionModifyEventSubscriptionRequestDict](amazon_documentdb/models/action_modify_event_subscription_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [ModifyEventSubscriptionErrorBody](amazon_documentdb/errors/modify_event_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyEventSubscriptionErrorBody](amazon_documentdb/errors/modify_event_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GlobalClusterApi

> Source: [GlobalClusterApi](amazon_documentdb/apis/global_cluster_api.py)

<details>
<summary><code>def create_global_cluster(body: ActionCreateGlobalClusterRequest | ActionCreateGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGlobalClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon DocumentDB global cluster that can span multiple multiple Amazon Web Services Regions. The global cluster contains one primary cluster with read-write capability, and up-to 10 read-only secondary clusters. Global clusters uses storage-based fast replication across regions with latencies less than one second, using dedicated infrastructure with no impact to your workload’s performance. You can create a global cluster that is initially empty, and then add a primary and a secondary to it. Or you can specify an existing cluster during the create operation, and this cluster becomes the primary of the global cluster. This action only applies to Amazon DocumentDB clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_cluster_api.with_raw_response.create_global_cluster(
    ActionCreateGlobalClusterRequest(global_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlobalClusterErrorBody
```

**Async**

```python
result = await async_client.global_cluster_api.with_raw_response.create_global_cluster(
    ActionCreateGlobalClusterRequest(global_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlobalClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateGlobalClusterRequest](amazon_documentdb/models/action_create_global_cluster_request.py) \| [ActionCreateGlobalClusterRequestDict](amazon_documentdb/models/action_create_global_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [CreateGlobalClusterErrorBody](amazon_documentdb/errors/create_global_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGlobalClusterErrorBody](amazon_documentdb/errors/create_global_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_global_cluster(body: ActionDeleteGlobalClusterRequest | ActionDeleteGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteGlobalClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a global cluster. The primary and secondary clusters must already be detached or deleted before attempting to delete a global cluster. This action only applies to Amazon DocumentDB clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_cluster_api.with_raw_response.delete_global_cluster(
    ActionDeleteGlobalClusterRequest(global_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGlobalClusterErrorBody
```

**Async**

```python
result = await async_client.global_cluster_api.with_raw_response.delete_global_cluster(
    ActionDeleteGlobalClusterRequest(global_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGlobalClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteGlobalClusterRequest](amazon_documentdb/models/action_delete_global_cluster_request.py) \| [ActionDeleteGlobalClusterRequestDict](amazon_documentdb/models/action_delete_global_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DeleteGlobalClusterErrorBody](amazon_documentdb/errors/delete_global_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteGlobalClusterErrorBody](amazon_documentdb/errors/delete_global_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_global_clusters(body: ActionDescribeGlobalClustersRequest | ActionDescribeGlobalClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGlobalClustersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about Amazon DocumentDB global clusters. This API supports pagination. This action only applies to Amazon DocumentDB clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_cluster_api.with_raw_response.describe_global_clusters(ActionDescribeGlobalClustersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGlobalClustersErrorBody
```

**Async**

```python
result = await async_client.global_cluster_api.with_raw_response.describe_global_clusters(
    ActionDescribeGlobalClustersRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGlobalClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeGlobalClustersRequest](amazon_documentdb/models/action_describe_global_clusters_request.py) \| [ActionDescribeGlobalClustersRequestDict](amazon_documentdb/models/action_describe_global_clusters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribeGlobalClustersErrorBody](amazon_documentdb/errors/describe_global_clusters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGlobalClustersErrorBody](amazon_documentdb/errors/describe_global_clusters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_global_cluster(body: ActionModifyGlobalClusterRequest | ActionModifyGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyGlobalClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modify a setting for an Amazon DocumentDB global cluster. You can change one or more configuration parameters (for example: deletion protection), or the global cluster identifier by specifying these parameters and the new values in the request. This action only applies to Amazon DocumentDB clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_cluster_api.with_raw_response.modify_global_cluster(
    ActionModifyGlobalClusterRequest(global_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyGlobalClusterErrorBody
```

**Async**

```python
result = await async_client.global_cluster_api.with_raw_response.modify_global_cluster(
    ActionModifyGlobalClusterRequest(global_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyGlobalClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyGlobalClusterRequest](amazon_documentdb/models/action_modify_global_cluster_request.py) \| [ActionModifyGlobalClusterRequestDict](amazon_documentdb/models/action_modify_global_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [ModifyGlobalClusterErrorBody](amazon_documentdb/errors/modify_global_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyGlobalClusterErrorBody](amazon_documentdb/errors/modify_global_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_documentdb/apis/operations.py)

<details>
<summary><code>def add_source_identifier_to_subscription(body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddSourceIdentifierToSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a source identifier to an existing event notification subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.add_source_identifier_to_subscription(
    ActionAddSourceIdentifierToSubscriptionRequest(
        subscription_name="some example string", source_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddSourceIdentifierToSubscriptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.add_source_identifier_to_subscription(
    ActionAddSourceIdentifierToSubscriptionRequest(
        subscription_name="some example string", source_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddSourceIdentifierToSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddSourceIdentifierToSubscriptionRequest](amazon_documentdb/models/action_add_source_identifier_to_subscription_request.py) \| [ActionAddSourceIdentifierToSubscriptionRequestDict](amazon_documentdb/models/action_add_source_identifier_to_subscription_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [AddSourceIdentifierToSubscriptionErrorBody](amazon_documentdb/errors/add_source_identifier_to_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddSourceIdentifierToSubscriptionErrorBody](amazon_documentdb/errors/add_source_identifier_to_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def apply_pending_maintenance_action(body: ActionApplyPendingMaintenanceActionRequest | ActionApplyPendingMaintenanceActionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ApplyPendingMaintenanceActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a pending maintenance action to a resource (for example, to an Amazon DocumentDB instance).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.apply_pending_maintenance_action(
    ActionApplyPendingMaintenanceActionRequest(
        resource_identifier="some example string", apply_action="some example string", opt_in_type="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApplyPendingMaintenanceActionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.apply_pending_maintenance_action(
    ActionApplyPendingMaintenanceActionRequest(
        resource_identifier="some example string", apply_action="some example string", opt_in_type="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApplyPendingMaintenanceActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionApplyPendingMaintenanceActionRequest](amazon_documentdb/models/action_apply_pending_maintenance_action_request.py) \| [ActionApplyPendingMaintenanceActionRequestDict](amazon_documentdb/models/action_apply_pending_maintenance_action_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [ApplyPendingMaintenanceActionErrorBody](amazon_documentdb/errors/apply_pending_maintenance_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ApplyPendingMaintenanceActionErrorBody](amazon_documentdb/errors/apply_pending_maintenance_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def apply_pending_maintenance_action1(*, body: PendingActionRequest | PendingActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApplyPendingMaintenanceActionOutput, ApplyPendingMaintenanceAction1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The type of pending maintenance action to be applied to the resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.apply_pending_maintenance_action1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApplyPendingMaintenanceActionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApplyPendingMaintenanceAction1ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.apply_pending_maintenance_action1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApplyPendingMaintenanceActionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApplyPendingMaintenanceAction1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PendingActionRequest](amazon_documentdb/models/pending_action_request.py) \| [PendingActionRequestDict](amazon_documentdb/models/pending_action_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[ApplyPendingMaintenanceActionOutput](amazon_documentdb/models/apply_pending_maintenance_action_output.py), [ApplyPendingMaintenanceAction1ErrorBody](amazon_documentdb/errors/apply_pending_maintenance_action1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApplyPendingMaintenanceActionOutput](amazon_documentdb/models/apply_pending_maintenance_action_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ApplyPendingMaintenanceAction1ErrorBody](amazon_documentdb/errors/apply_pending_maintenance_action1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_documentdb/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def copy_cluster_snapshot(snapshot_arn: str, *, body: ClusterSnapshotCopyRequest | ClusterSnapshotCopyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CopyClusterSnapshotOutput, CopyClusterSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copies a snapshot of an elastic cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.copy_cluster_snapshot(
    "some example string", body=ClusterSnapshotCopyRequest(target_snapshot_name="sampleSnapshotName")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CopyClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyClusterSnapshotErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.copy_cluster_snapshot(
    "some example string", body=ClusterSnapshotCopyRequest(target_snapshot_name="sampleSnapshotName")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CopyClusterSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyClusterSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>snapshot_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) identifier of the elastic cluster snapshot. |
| <code>body</code> | <code>[ClusterSnapshotCopyRequest](amazon_documentdb/models/cluster_snapshot_copy_request.py) \| [ClusterSnapshotCopyRequestDict](amazon_documentdb/models/cluster_snapshot_copy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[CopyClusterSnapshotOutput](amazon_documentdb/models/copy_cluster_snapshot_output.py), [CopyClusterSnapshotErrorBody](amazon_documentdb/errors/copy_cluster_snapshot_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CopyClusterSnapshotOutput](amazon_documentdb/models/copy_cluster_snapshot_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CopyClusterSnapshotErrorBody](amazon_documentdb/errors/copy_cluster_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_documentdb/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_documentdb/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def copy_db_cluster_parameter_group(body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CopyDbClusterParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copies the specified cluster parameter group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.copy_db_cluster_parameter_group(
    ActionCopyDbClusterParameterGroupRequest(
        source_db_cluster_parameter_group_identifier="some example string",
        target_db_cluster_parameter_group_identifier="some example string",
        target_db_cluster_parameter_group_description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyDbClusterParameterGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.copy_db_cluster_parameter_group(
    ActionCopyDbClusterParameterGroupRequest(
        source_db_cluster_parameter_group_identifier="some example string",
        target_db_cluster_parameter_group_identifier="some example string",
        target_db_cluster_parameter_group_description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyDbClusterParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCopyDbClusterParameterGroupRequest](amazon_documentdb/models/action_copy_db_cluster_parameter_group_request.py) \| [ActionCopyDbClusterParameterGroupRequestDict](amazon_documentdb/models/action_copy_db_cluster_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [CopyDbClusterParameterGroupErrorBody](amazon_documentdb/errors/copy_db_cluster_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CopyDbClusterParameterGroupErrorBody](amazon_documentdb/errors/copy_db_cluster_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def copy_db_cluster_snapshot(body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CopyDbClusterSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copies a snapshot of a cluster. To copy a cluster snapshot from a shared manual cluster snapshot, SourceDBClusterSnapshotIdentifier must be the Amazon Resource Name (ARN) of the shared cluster snapshot. You can only copy a shared DB cluster snapshot, whether encrypted or not, in the same Amazon Web Services Region. To cancel the copy operation after it is in progress, delete the target cluster snapshot identified by TargetDBClusterSnapshotIdentifier while that cluster snapshot is in the copying status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.copy_db_cluster_snapshot(
    ActionCopyDbClusterSnapshotRequest(
        source_db_cluster_snapshot_identifier="some example string",
        target_db_cluster_snapshot_identifier="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyDbClusterSnapshotErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.copy_db_cluster_snapshot(
    ActionCopyDbClusterSnapshotRequest(
        source_db_cluster_snapshot_identifier="some example string",
        target_db_cluster_snapshot_identifier="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyDbClusterSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCopyDbClusterSnapshotRequest](amazon_documentdb/models/action_copy_db_cluster_snapshot_request.py) \| [ActionCopyDbClusterSnapshotRequestDict](amazon_documentdb/models/action_copy_db_cluster_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [CopyDbClusterSnapshotErrorBody](amazon_documentdb/errors/copy_db_cluster_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CopyDbClusterSnapshotErrorBody](amazon_documentdb/errors/copy_db_cluster_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_instance(body: ActionDeleteDbInstanceRequest | ActionDeleteDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDbInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a previously provisioned instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_db_instance(
    ActionDeleteDbInstanceRequest(db_instance_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbInstanceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_db_instance(
    ActionDeleteDbInstanceRequest(db_instance_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteDbInstanceRequest](amazon_documentdb/models/action_delete_db_instance_request.py) \| [ActionDeleteDbInstanceRequestDict](amazon_documentdb/models/action_delete_db_instance_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DeleteDbInstanceErrorBody](amazon_documentdb/errors/delete_db_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDbInstanceErrorBody](amazon_documentdb/errors/delete_db_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_certificates(body: ActionDescribeCertificatesRequest | ActionDescribeCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of certificate authority (CA) certificates provided by Amazon DocumentDB for this Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_certificates(ActionDescribeCertificatesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCertificatesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_certificates(ActionDescribeCertificatesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeCertificatesRequest](amazon_documentdb/models/action_describe_certificates_request.py) \| [ActionDescribeCertificatesRequestDict](amazon_documentdb/models/action_describe_certificates_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribeCertificatesErrorBody](amazon_documentdb/errors/describe_certificates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCertificatesErrorBody](amazon_documentdb/errors/describe_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_cluster_parameters(body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbClusterParametersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the detailed parameter list for a particular cluster parameter group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_db_cluster_parameters(
    ActionDescribeDbClusterParametersRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterParametersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_db_cluster_parameters(
    ActionDescribeDbClusterParametersRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterParametersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbClusterParametersRequest](amazon_documentdb/models/action_describe_db_cluster_parameters_request.py) \| [ActionDescribeDbClusterParametersRequestDict](amazon_documentdb/models/action_describe_db_cluster_parameters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribeDbClusterParametersErrorBody](amazon_documentdb/errors/describe_db_cluster_parameters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbClusterParametersErrorBody](amazon_documentdb/errors/describe_db_cluster_parameters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_cluster_snapshot_attributes(body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbClusterSnapshotAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of cluster snapshot attribute names and values for a manual DB cluster snapshot. When you share snapshots with other Amazon Web Services accounts, DescribeDBClusterSnapshotAttributes returns the restore attribute and a list of IDs for the Amazon Web Services accounts that are authorized to copy or restore the manual cluster snapshot. If all is included in the list of values for the restore attribute, then the manual cluster snapshot is public and can be copied or restored by all Amazon Web Services accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_db_cluster_snapshot_attributes(
    ActionDescribeDbClusterSnapshotAttributesRequest(db_cluster_snapshot_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterSnapshotAttributesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_db_cluster_snapshot_attributes(
    ActionDescribeDbClusterSnapshotAttributesRequest(db_cluster_snapshot_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterSnapshotAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbClusterSnapshotAttributesRequest](amazon_documentdb/models/action_describe_db_cluster_snapshot_attributes_request.py) \| [ActionDescribeDbClusterSnapshotAttributesRequestDict](amazon_documentdb/models/action_describe_db_cluster_snapshot_attributes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribeDbClusterSnapshotAttributesErrorBody](amazon_documentdb/errors/describe_db_cluster_snapshot_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbClusterSnapshotAttributesErrorBody](amazon_documentdb/errors/describe_db_cluster_snapshot_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_engine_versions(body: ActionDescribeDbEngineVersionsRequest | ActionDescribeDbEngineVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the available engines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_db_engine_versions(ActionDescribeDbEngineVersionsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_db_engine_versions(
    ActionDescribeDbEngineVersionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbEngineVersionsRequest](amazon_documentdb/models/action_describe_db_engine_versions_request.py) \| [ActionDescribeDbEngineVersionsRequestDict](amazon_documentdb/models/action_describe_db_engine_versions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RawError](amazon_documentdb/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_documentdb/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_engine_default_cluster_parameters(body: ActionDescribeEngineDefaultClusterParametersRequest | ActionDescribeEngineDefaultClusterParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the default engine and system parameter information for the cluster database engine.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_engine_default_cluster_parameters(
    ActionDescribeEngineDefaultClusterParametersRequest(db_parameter_group_family="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_engine_default_cluster_parameters(
    ActionDescribeEngineDefaultClusterParametersRequest(db_parameter_group_family="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeEngineDefaultClusterParametersRequest](amazon_documentdb/models/action_describe_engine_default_cluster_parameters_request.py) \| [ActionDescribeEngineDefaultClusterParametersRequestDict](amazon_documentdb/models/action_describe_engine_default_cluster_parameters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RawError](amazon_documentdb/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_documentdb/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_categories(body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays a list of categories for all event source types, or, if specified, for a specified source type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_event_categories(ActionDescribeEventCategoriesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_event_categories(
    ActionDescribeEventCategoriesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeEventCategoriesRequest](amazon_documentdb/models/action_describe_event_categories_request.py) \| [ActionDescribeEventCategoriesRequestDict](amazon_documentdb/models/action_describe_event_categories_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RawError](amazon_documentdb/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_documentdb/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_events(body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns events related to instances, security groups, snapshots, and DB parameter groups for the past 14 days. You can obtain events specific to a particular DB instance, security group, snapshot, or parameter group by providing the name as a parameter. By default, the events of the past hour are returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_events(ActionDescribeEventsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_events(ActionDescribeEventsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeEventsRequest](amazon_documentdb/models/action_describe_events_request.py) \| [ActionDescribeEventsRequestDict](amazon_documentdb/models/action_describe_events_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RawError](amazon_documentdb/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_documentdb/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_orderable_db_instance_options(body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of orderable instance options for the specified engine.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_orderable_db_instance_options(
    ActionDescribeOrderableDbInstanceOptionsRequest(engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_orderable_db_instance_options(
    ActionDescribeOrderableDbInstanceOptionsRequest(engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeOrderableDbInstanceOptionsRequest](amazon_documentdb/models/action_describe_orderable_db_instance_options_request.py) \| [ActionDescribeOrderableDbInstanceOptionsRequestDict](amazon_documentdb/models/action_describe_orderable_db_instance_options_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RawError](amazon_documentdb/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_documentdb/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_pending_maintenance_actions(body: ActionDescribePendingMaintenanceActionsRequest | ActionDescribePendingMaintenanceActionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribePendingMaintenanceActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of resources (for example, instances) that have at least one pending maintenance action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_pending_maintenance_actions(
    ActionDescribePendingMaintenanceActionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePendingMaintenanceActionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_pending_maintenance_actions(
    ActionDescribePendingMaintenanceActionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePendingMaintenanceActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribePendingMaintenanceActionsRequest](amazon_documentdb/models/action_describe_pending_maintenance_actions_request.py) \| [ActionDescribePendingMaintenanceActionsRequestDict](amazon_documentdb/models/action_describe_pending_maintenance_actions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [DescribePendingMaintenanceActionsErrorBody](amazon_documentdb/errors/describe_pending_maintenance_actions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribePendingMaintenanceActionsErrorBody](amazon_documentdb/errors/describe_pending_maintenance_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_serverless_v2_platform_versions(body: ActionDescribeServerlessV2PlatformVersionsRequest | ActionDescribeServerlessV2PlatformVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the properties of specific platform versions for Amazon DocumentDB Serverless v2.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_serverless_v2_platform_versions(
    ActionDescribeServerlessV2PlatformVersionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_serverless_v2_platform_versions(
    ActionDescribeServerlessV2PlatformVersionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeServerlessV2PlatformVersionsRequest](amazon_documentdb/models/action_describe_serverless_v2_platform_versions_request.py) \| [ActionDescribeServerlessV2PlatformVersionsRequestDict](amazon_documentdb/models/action_describe_serverless_v2_platform_versions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RawError](amazon_documentdb/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_documentdb/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def failover_db_cluster(body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, FailoverDbClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Forces a failover for a cluster. A failover for a cluster promotes one of the Amazon DocumentDB replicas (read-only instances) in the cluster to be the primary instance (the cluster writer). If the primary instance fails, Amazon DocumentDB automatically fails over to an Amazon DocumentDB replica, if one exists. You can force a failover when you want to simulate a failure of a primary instance for testing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.failover_db_cluster(ActionFailoverDbClusterRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverDbClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.failover_db_cluster(ActionFailoverDbClusterRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverDbClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionFailoverDbClusterRequest](amazon_documentdb/models/action_failover_db_cluster_request.py) \| [ActionFailoverDbClusterRequestDict](amazon_documentdb/models/action_failover_db_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [FailoverDbClusterErrorBody](amazon_documentdb/errors/failover_db_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[FailoverDbClusterErrorBody](amazon_documentdb/errors/failover_db_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def failover_global_cluster(body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, FailoverGlobalClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Promotes the specified secondary DB cluster to be the primary DB cluster in the global cluster when failing over a global cluster occurs. Use this operation to respond to an unplanned event, such as a regional disaster in the primary region. Failing over can result in a loss of write transaction data that wasn't replicated to the chosen secondary before the failover event occurred. However, the recovery process that promotes a DB instance on the chosen seconday DB cluster to be the primary writer DB instance guarantees that the data is in a transactionally consistent state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.failover_global_cluster(
    ActionFailoverGlobalClusterRequest(
        global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverGlobalClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.failover_global_cluster(
    ActionFailoverGlobalClusterRequest(
        global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverGlobalClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionFailoverGlobalClusterRequest](amazon_documentdb/models/action_failover_global_cluster_request.py) \| [ActionFailoverGlobalClusterRequestDict](amazon_documentdb/models/action_failover_global_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [FailoverGlobalClusterErrorBody](amazon_documentdb/errors/failover_global_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[FailoverGlobalClusterErrorBody](amazon_documentdb/errors/failover_global_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pending_maintenance_action(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPendingMaintenanceActionOutput, GetPendingMaintenanceActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all maintenance actions that are pending.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_pending_maintenance_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPendingMaintenanceActionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPendingMaintenanceActionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_pending_maintenance_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPendingMaintenanceActionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPendingMaintenanceActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | Retrieves pending maintenance actions for a specific Amazon Resource Name (ARN). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[GetPendingMaintenanceActionOutput](amazon_documentdb/models/get_pending_maintenance_action_output.py), [GetPendingMaintenanceActionErrorBody](amazon_documentdb/errors/get_pending_maintenance_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPendingMaintenanceActionOutput](amazon_documentdb/models/get_pending_maintenance_action_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPendingMaintenanceActionErrorBody](amazon_documentdb/errors/get_pending_maintenance_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_documentdb/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_cluster_snapshots2(*, cluster_arn: str | None = None, next_token: str | None = None, max_results: int | None = None, snapshot_type: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListClusterSnapshotsOutput, ListClusterSnapshots2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about snapshots for a specified elastic cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_cluster_snapshots2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClusterSnapshotsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClusterSnapshots2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_cluster_snapshots2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClusterSnapshotsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClusterSnapshots2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cluster_arn</code> | <code>str \| None</code> | The ARN identifier of the elastic cluster.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond this token, up to the value specified by max-results. If there is no more data in the responce, the nextToken will not be returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of elastic cluster snapshot results to receive in the response.<br>**Default**: <code>None</code> |
| <code>snapshot_type</code> | <code>str \| None</code> | The type of cluster snapshots to be returned. You can specify one of the following values: automated - Return all cluster snapshots that Amazon DocumentDB has automatically created for your Amazon Web Services account. manual - Return all cluster snapshots that you have manually created for your Amazon Web Services account.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[ListClusterSnapshotsOutput](amazon_documentdb/models/list_cluster_snapshots_output.py), [ListClusterSnapshots2ErrorBody](amazon_documentdb/errors/list_cluster_snapshots2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListClusterSnapshotsOutput](amazon_documentdb/models/list_cluster_snapshots_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListClusterSnapshots2ErrorBody](amazon_documentdb/errors/list_cluster_snapshots2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_clusters2(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListClustersOutput, ListClusters2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about provisioned Amazon DocumentDB elastic clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_clusters2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClustersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClusters2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_clusters2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClustersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClusters2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond this token, up to the value specified by max-results. If there is no more data in the responce, the nextToken will not be returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of elastic cluster snapshot results to receive in the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[ListClustersOutput](amazon_documentdb/models/list_clusters_output.py), [ListClusters2ErrorBody](amazon_documentdb/errors/list_clusters2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListClustersOutput](amazon_documentdb/models/list_clusters_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListClusters2ErrorBody](amazon_documentdb/errors/list_clusters2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pending_maintenance_actions(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPendingMaintenanceActionsOutput, ListPendingMaintenanceActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of all maintenance actions that are pending.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_pending_maintenance_actions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPendingMaintenanceActionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPendingMaintenanceActionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_pending_maintenance_actions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPendingMaintenanceActionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPendingMaintenanceActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by maxResults.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to include in the response. If more records exist than the specified maxResults value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[ListPendingMaintenanceActionsOutput](amazon_documentdb/models/list_pending_maintenance_actions_output.py), [ListPendingMaintenanceActionsErrorBody](amazon_documentdb/errors/list_pending_maintenance_actions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPendingMaintenanceActionsOutput](amazon_documentdb/models/list_pending_maintenance_actions_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPendingMaintenanceActionsErrorBody](amazon_documentdb/errors/list_pending_maintenance_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_db_cluster_snapshot_attribute(body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDbClusterSnapshotAttributeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an attribute and values to, or removes an attribute and values from, a manual cluster snapshot. To share a manual cluster snapshot with other Amazon Web Services accounts, specify restore as the AttributeName, and use the ValuesToAdd parameter to add a list of IDs of the Amazon Web Services accounts that are authorized to restore the manual cluster snapshot. Use the value all to make the manual cluster snapshot public, which means that it can be copied or restored by all Amazon Web Services accounts. Do not add the all value for any manual cluster snapshots that contain private information that you don't want available to all Amazon Web Services accounts. If a manual cluster snapshot is encrypted, it can be shared, but only by specifying a list of authorized Amazon Web Services account IDs for the ValuesToAdd parameter. You can't use all as a value for that parameter in this case.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_db_cluster_snapshot_attribute(
    ActionModifyDbClusterSnapshotAttributeRequest(
        db_cluster_snapshot_identifier="some example string", attribute_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterSnapshotAttributeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_db_cluster_snapshot_attribute(
    ActionModifyDbClusterSnapshotAttributeRequest(
        db_cluster_snapshot_identifier="some example string", attribute_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterSnapshotAttributeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyDbClusterSnapshotAttributeRequest](amazon_documentdb/models/action_modify_db_cluster_snapshot_attribute_request.py) \| [ActionModifyDbClusterSnapshotAttributeRequestDict](amazon_documentdb/models/action_modify_db_cluster_snapshot_attribute_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [ModifyDbClusterSnapshotAttributeErrorBody](amazon_documentdb/errors/modify_db_cluster_snapshot_attribute_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDbClusterSnapshotAttributeErrorBody](amazon_documentdb/errors/modify_db_cluster_snapshot_attribute_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_db_instance(body: ActionModifyDbInstanceRequest | ActionModifyDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDbInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies settings for an instance. You can change one or more database configuration parameters by specifying these parameters and the new values in the request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_db_instance(
    ActionModifyDbInstanceRequest(db_instance_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbInstanceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_db_instance(
    ActionModifyDbInstanceRequest(db_instance_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyDbInstanceRequest](amazon_documentdb/models/action_modify_db_instance_request.py) \| [ActionModifyDbInstanceRequestDict](amazon_documentdb/models/action_modify_db_instance_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [ModifyDbInstanceErrorBody](amazon_documentdb/errors/modify_db_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDbInstanceErrorBody](amazon_documentdb/errors/modify_db_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_db_instance(body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebootDbInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You might need to reboot your instance, usually for maintenance reasons. For example, if you make certain changes, or if you change the cluster parameter group that is associated with the instance, you must reboot the instance for the changes to take effect. Rebooting an instance restarts the database engine service. Rebooting an instance results in a momentary outage, during which the instance status is set to rebooting.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reboot_db_instance(
    ActionRebootDbInstanceRequest(db_instance_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootDbInstanceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reboot_db_instance(
    ActionRebootDbInstanceRequest(db_instance_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootDbInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRebootDbInstanceRequest](amazon_documentdb/models/action_reboot_db_instance_request.py) \| [ActionRebootDbInstanceRequestDict](amazon_documentdb/models/action_reboot_db_instance_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RebootDbInstanceErrorBody](amazon_documentdb/errors/reboot_db_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebootDbInstanceErrorBody](amazon_documentdb/errors/reboot_db_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_from_global_cluster(body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveFromGlobalClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches an Amazon DocumentDB secondary cluster from a global cluster. The cluster becomes a standalone cluster with read-write capability instead of being read-only and receiving data from a primary in a different region. This action only applies to Amazon DocumentDB clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.remove_from_global_cluster(
    ActionRemoveFromGlobalClusterRequest(
        global_cluster_identifier="some example string", db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveFromGlobalClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_from_global_cluster(
    ActionRemoveFromGlobalClusterRequest(
        global_cluster_identifier="some example string", db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveFromGlobalClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveFromGlobalClusterRequest](amazon_documentdb/models/action_remove_from_global_cluster_request.py) \| [ActionRemoveFromGlobalClusterRequestDict](amazon_documentdb/models/action_remove_from_global_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RemoveFromGlobalClusterErrorBody](amazon_documentdb/errors/remove_from_global_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveFromGlobalClusterErrorBody](amazon_documentdb/errors/remove_from_global_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_source_identifier_from_subscription(body: ActionRemoveSourceIdentifierFromSubscriptionRequest | ActionRemoveSourceIdentifierFromSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveSourceIdentifierFromSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a source identifier from an existing Amazon DocumentDB event notification subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.remove_source_identifier_from_subscription(
    ActionRemoveSourceIdentifierFromSubscriptionRequest(
        subscription_name="some example string", source_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveSourceIdentifierFromSubscriptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_source_identifier_from_subscription(
    ActionRemoveSourceIdentifierFromSubscriptionRequest(
        subscription_name="some example string", source_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveSourceIdentifierFromSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveSourceIdentifierFromSubscriptionRequest](amazon_documentdb/models/action_remove_source_identifier_from_subscription_request.py) \| [ActionRemoveSourceIdentifierFromSubscriptionRequestDict](amazon_documentdb/models/action_remove_source_identifier_from_subscription_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RemoveSourceIdentifierFromSubscriptionErrorBody](amazon_documentdb/errors/remove_source_identifier_from_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveSourceIdentifierFromSubscriptionErrorBody](amazon_documentdb/errors/remove_source_identifier_from_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_cluster_from_snapshot(snapshot_arn: str, *, body: ClusterSnapshotRestoreRequest | ClusterSnapshotRestoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RestoreClusterFromSnapshotOutput, RestoreClusterFromSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restores an elastic cluster from a snapshot.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.restore_cluster_from_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestoreClusterFromSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreClusterFromSnapshotErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.restore_cluster_from_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestoreClusterFromSnapshotOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreClusterFromSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>snapshot_arn</code> | <code>str</code> | The ARN identifier of the elastic cluster snapshot. |
| <code>body</code> | <code>[ClusterSnapshotRestoreRequest](amazon_documentdb/models/cluster_snapshot_restore_request.py) \| [ClusterSnapshotRestoreRequestDict](amazon_documentdb/models/cluster_snapshot_restore_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[RestoreClusterFromSnapshotOutput](amazon_documentdb/models/restore_cluster_from_snapshot_output.py), [RestoreClusterFromSnapshotErrorBody](amazon_documentdb/errors/restore_cluster_from_snapshot_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RestoreClusterFromSnapshotOutput](amazon_documentdb/models/restore_cluster_from_snapshot_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[RestoreClusterFromSnapshotErrorBody](amazon_documentdb/errors/restore_cluster_from_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_documentdb/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_documentdb/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartClusterOutput, StartClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restarts the stopped elastic cluster that is specified by clusterARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_cluster("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_cluster("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cluster_arn</code> | <code>str</code> | The ARN identifier of the elastic cluster. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[StartClusterOutput](amazon_documentdb/models/start_cluster_output.py), [StartClusterErrorBody](amazon_documentdb/errors/start_cluster_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartClusterOutput](amazon_documentdb/models/start_cluster_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartClusterErrorBody](amazon_documentdb/errors/start_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopClusterOutput, StopClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the running elastic cluster that is specified by clusterArn. The elastic cluster must be in the available state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_cluster("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_cluster("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopClusterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cluster_arn</code> | <code>str</code> | The ARN identifier of the elastic cluster. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[StopClusterOutput](amazon_documentdb/models/stop_cluster_output.py), [StopClusterErrorBody](amazon_documentdb/errors/stop_cluster_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopClusterOutput](amazon_documentdb/models/stop_cluster_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopClusterErrorBody](amazon_documentdb/errors/stop_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_documentdb/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def switchover_global_cluster(body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SwitchoverGlobalClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Switches over the specified secondary Amazon DocumentDB cluster to be the new primary Amazon DocumentDB cluster in the global database cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.switchover_global_cluster(
    ActionSwitchoverGlobalClusterRequest(
        global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SwitchoverGlobalClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.switchover_global_cluster(
    ActionSwitchoverGlobalClusterRequest(
        global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SwitchoverGlobalClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSwitchoverGlobalClusterRequest](amazon_documentdb/models/action_switchover_global_cluster_request.py) \| [ActionSwitchoverGlobalClusterRequestDict](amazon_documentdb/models/action_switchover_global_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [SwitchoverGlobalClusterErrorBody](amazon_documentdb/errors/switchover_global_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SwitchoverGlobalClusterErrorBody](amazon_documentdb/errors/switchover_global_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TagApi

> Source: [TagApi](amazon_documentdb/apis/tag_api.py)

<details>
<summary><code>def add_tags_to_resource(body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddTagsToResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds metadata tags to an Amazon DocumentDB resource. You can use these tags with cost allocation reporting to track costs that are associated with Amazon DocumentDB resources or in a Condition statement in an Identity and Access Management (IAM) policy for Amazon DocumentDB.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.add_tags_to_resource(
    ActionAddTagsToResourceRequest(resource_name="some example string", tags=[TagModel()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.add_tags_to_resource(
    ActionAddTagsToResourceRequest(resource_name="some example string", tags=[TagModel()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddTagsToResourceRequest](amazon_documentdb/models/action_add_tags_to_resource_request.py) \| [ActionAddTagsToResourceRequestDict](amazon_documentdb/models/action_add_tags_to_resource_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [AddTagsToResourceErrorBody](amazon_documentdb/errors/add_tags_to_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddTagsToResourceErrorBody](amazon_documentdb/errors/add_tags_to_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all tags on an Amazon DocumentDB resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.list_tags_for_resource(
    ActionListTagsForResourceRequest(resource_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.list_tags_for_resource(
    ActionListTagsForResourceRequest(resource_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListTagsForResourceRequest](amazon_documentdb/models/action_list_tags_for_resource_request.py) \| [ActionListTagsForResourceRequestDict](amazon_documentdb/models/action_list_tags_for_resource_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_documentdb/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_documentdb/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all tags on a elastic cluster resource

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN identifier of the elastic cluster resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;[ListTagsForResourceResponse](amazon_documentdb/models/list_tags_for_resource_response.py), [ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody](amazon_documentdb/errors/list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_documentdb/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody](amazon_documentdb/errors/list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags_from_resource(body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveTagsFromResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes metadata tags from an Amazon DocumentDB resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.remove_tags_from_resource(
    ActionRemoveTagsFromResourceRequest(resource_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.remove_tags_from_resource(
    ActionRemoveTagsFromResourceRequest(resource_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveTagsFromResourceRequest](amazon_documentdb/models/action_remove_tags_from_resource_request.py) \| [ActionRemoveTagsFromResourceRequestDict](amazon_documentdb/models/action_remove_tags_from_resource_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;None, [RemoveTagsFromResourceErrorBody](amazon_documentdb/errors/remove_tags_from_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveTagsFromResourceErrorBody](amazon_documentdb/errors/remove_tags_from_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_documentdb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds metadata tags to an elastic cluster resource

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN identifier of the elastic cluster resource. |
| <code>body</code> | <code>[TagsRequest](amazon_documentdb/models/tags_request.py) \| [TagsRequestDict](amazon_documentdb/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_documentdb/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_documentdb/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes metadata tags from an elastic cluster resource

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN identifier of the elastic cluster resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys to be removed from the elastic cluster resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_documentdb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_documentdb/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_documentdb/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_documentdb/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_documentdb/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_documentdb/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_documentdb/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_documentdb/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_documentdb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

