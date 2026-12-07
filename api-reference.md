# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonDocumentdbClient](amazon_documentdb/client.py)

## AmazonDocumentdbApi

> Source: [AmazonDocumentdbApi](amazon_documentdb/apis/amazon_documentdb_api.py)

<details>
<summary><code>def create_db_cluster(body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.amazon_documentdb_api.create_db_cluster(
        ActionCreateDbClusterRequest(db_cluster_identifier="some example string", engine="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbClusterErrorBody
```

**Async**

```python
try:
    await async_client.amazon_documentdb_api.create_db_cluster(
        ActionCreateDbClusterRequest(db_cluster_identifier="some example string", engine="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CreateDbClusterErrorBody](amazon_documentdb/errors/create_db_cluster_error.py)&#93;</code>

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
<summary><code>def create_db_instance(body: ActionCreateDbInstanceRequest | ActionCreateDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.amazon_documentdb_api.create_db_instance(
        ActionCreateDbInstanceRequest(
            db_instance_identifier="some example string",
            db_instance_class="some example string",
            engine="some example string",
            db_cluster_identifier="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbInstanceErrorBody
```

**Async**

```python
try:
    await async_client.amazon_documentdb_api.create_db_instance(
        ActionCreateDbInstanceRequest(
            db_instance_identifier="some example string",
            db_instance_class="some example string",
            engine="some example string",
            db_cluster_identifier="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbInstanceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CreateDbInstanceErrorBody](amazon_documentdb/errors/create_db_instance_error.py)&#93;</code>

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
<summary><code>def delete_db_cluster(body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.amazon_documentdb_api.delete_db_cluster(
        ActionDeleteDbClusterRequest(db_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbClusterErrorBody
```

**Async**

```python
try:
    await async_client.amazon_documentdb_api.delete_db_cluster(
        ActionDeleteDbClusterRequest(db_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DeleteDbClusterErrorBody](amazon_documentdb/errors/delete_db_cluster_error.py)&#93;</code>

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
<summary><code>def describe_db_clusters(body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.amazon_documentdb_api.describe_db_clusters(ActionDescribeDbClustersRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClustersErrorBody
```

**Async**

```python
try:
    await async_client.amazon_documentdb_api.describe_db_clusters(ActionDescribeDbClustersRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClustersErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribeDbClustersErrorBody](amazon_documentdb/errors/describe_db_clusters_error.py)&#93;</code>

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
<summary><code>def describe_db_instances(body: ActionDescribeDbInstancesRequest | ActionDescribeDbInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.amazon_documentdb_api.describe_db_instances(ActionDescribeDbInstancesRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbInstancesErrorBody
```

**Async**

```python
try:
    await async_client.amazon_documentdb_api.describe_db_instances(ActionDescribeDbInstancesRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbInstancesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribeDbInstancesErrorBody](amazon_documentdb/errors/describe_db_instances_error.py)&#93;</code>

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
<summary><code>def create_cluster(*, body: ClusterRequest | ClusterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateClusterOutput</code></summary>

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
try:
    response = client.cluster_api.create_cluster()
    # TODO: Handle 'response' of type CreateClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.cluster_api.create_cluster()
    # TODO: Handle 'response' of type CreateClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateClusterErrorBody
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

**OnSuccess**: <code>[CreateClusterOutput](amazon_documentdb/models/create_cluster_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CreateClusterErrorBody](amazon_documentdb/errors/create_cluster_error.py)&#93;</code>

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
<summary><code>def delete_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteClusterOutput</code></summary>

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
try:
    response = client.cluster_api.delete_cluster("some example string")
    # TODO: Handle 'response' of type DeleteClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.cluster_api.delete_cluster("some example string")
    # TODO: Handle 'response' of type DeleteClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClusterErrorBody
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

**OnSuccess**: <code>[DeleteClusterOutput](amazon_documentdb/models/delete_cluster_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DeleteClusterErrorBody](amazon_documentdb/errors/delete_cluster_error.py)&#93;</code>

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
<summary><code>def get_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetClusterOutput</code></summary>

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
try:
    response = client.cluster_api.get_cluster("some example string")
    # TODO: Handle 'response' of type GetClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.cluster_api.get_cluster("some example string")
    # TODO: Handle 'response' of type GetClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterErrorBody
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

**OnSuccess**: <code>[GetClusterOutput](amazon_documentdb/models/get_cluster_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[GetClusterErrorBody](amazon_documentdb/errors/get_cluster_error.py)&#93;</code>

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
<summary><code>def list_clusters(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListClustersOutput</code></summary>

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
try:
    response = client.cluster_api.list_clusters()
    # TODO: Handle 'response' of type ListClustersOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClustersErrorBody
```

**Async**

```python
try:
    response = await async_client.cluster_api.list_clusters()
    # TODO: Handle 'response' of type ListClustersOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClustersErrorBody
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

**OnSuccess**: <code>[ListClustersOutput](amazon_documentdb/models/list_clusters_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ListClustersErrorBody](amazon_documentdb/errors/list_clusters_error.py)&#93;</code>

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
<summary><code>def update_cluster(cluster_arn: str, *, body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateClusterOutput</code></summary>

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
try:
    response = client.cluster_api.update_cluster("some example string")
    # TODO: Handle 'response' of type UpdateClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.cluster_api.update_cluster("some example string")
    # TODO: Handle 'response' of type UpdateClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClusterErrorBody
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

**OnSuccess**: <code>[UpdateClusterOutput](amazon_documentdb/models/update_cluster_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[UpdateClusterErrorBody](amazon_documentdb/errors/update_cluster_error.py)&#93;</code>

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
<summary><code>def create_cluster_snapshot(*, body: ClusterSnapshotRequest | ClusterSnapshotRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateClusterSnapshotOutput</code></summary>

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
try:
    response = client.cluster_snapshot_api.create_cluster_snapshot()
    # TODO: Handle 'response' of type CreateClusterSnapshotOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateClusterSnapshotErrorBody
```

**Async**

```python
try:
    response = await async_client.cluster_snapshot_api.create_cluster_snapshot()
    # TODO: Handle 'response' of type CreateClusterSnapshotOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateClusterSnapshotErrorBody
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

**OnSuccess**: <code>[CreateClusterSnapshotOutput](amazon_documentdb/models/create_cluster_snapshot_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CreateClusterSnapshotErrorBody](amazon_documentdb/errors/create_cluster_snapshot_error.py)&#93;</code>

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
<summary><code>def delete_cluster_snapshot(snapshot_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteClusterSnapshotOutput</code></summary>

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
try:
    response = client.cluster_snapshot_api.delete_cluster_snapshot("some example string")
    # TODO: Handle 'response' of type DeleteClusterSnapshotOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClusterSnapshotErrorBody
```

**Async**

```python
try:
    response = await async_client.cluster_snapshot_api.delete_cluster_snapshot("some example string")
    # TODO: Handle 'response' of type DeleteClusterSnapshotOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClusterSnapshotErrorBody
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

**OnSuccess**: <code>[DeleteClusterSnapshotOutput](amazon_documentdb/models/delete_cluster_snapshot_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DeleteClusterSnapshotErrorBody](amazon_documentdb/errors/delete_cluster_snapshot_error.py)&#93;</code>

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
<summary><code>def get_cluster_snapshot(snapshot_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetClusterSnapshotOutput</code></summary>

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
try:
    response = client.cluster_snapshot_api.get_cluster_snapshot("some example string")
    # TODO: Handle 'response' of type GetClusterSnapshotOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterSnapshotErrorBody
```

**Async**

```python
try:
    response = await async_client.cluster_snapshot_api.get_cluster_snapshot("some example string")
    # TODO: Handle 'response' of type GetClusterSnapshotOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterSnapshotErrorBody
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

**OnSuccess**: <code>[GetClusterSnapshotOutput](amazon_documentdb/models/get_cluster_snapshot_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[GetClusterSnapshotErrorBody](amazon_documentdb/errors/get_cluster_snapshot_error.py)&#93;</code>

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
<summary><code>def list_cluster_snapshots(*, cluster_arn: str | None = None, next_token: str | None = None, max_results: int | None = None, snapshot_type: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListClusterSnapshotsOutput</code></summary>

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
try:
    response = client.cluster_snapshot_api.list_cluster_snapshots()
    # TODO: Handle 'response' of type ListClusterSnapshotsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClusterSnapshotsErrorBody
```

**Async**

```python
try:
    response = await async_client.cluster_snapshot_api.list_cluster_snapshots()
    # TODO: Handle 'response' of type ListClusterSnapshotsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClusterSnapshotsErrorBody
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

**OnSuccess**: <code>[ListClusterSnapshotsOutput](amazon_documentdb/models/list_cluster_snapshots_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ListClusterSnapshotsErrorBody](amazon_documentdb/errors/list_cluster_snapshots_error.py)&#93;</code>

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
<summary><code>def create_db_cluster2(body: ActionCreateDbClusterRequest | ActionCreateDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_api.create_db_cluster2(
        ActionCreateDbClusterRequest(db_cluster_identifier="some example string", engine="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbCluster2ErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_api.create_db_cluster2(
        ActionCreateDbClusterRequest(db_cluster_identifier="some example string", engine="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbCluster2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CreateDbCluster2ErrorBody](amazon_documentdb/errors/create_db_cluster2_error.py)&#93;</code>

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
<summary><code>def delete_db_cluster2(body: ActionDeleteDbClusterRequest | ActionDeleteDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_api.delete_db_cluster2(ActionDeleteDbClusterRequest(db_cluster_identifier="some example string"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbCluster2ErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_api.delete_db_cluster2(
        ActionDeleteDbClusterRequest(db_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbCluster2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DeleteDbCluster2ErrorBody](amazon_documentdb/errors/delete_db_cluster2_error.py)&#93;</code>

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
<summary><code>def describe_db_clusters2(body: ActionDescribeDbClustersRequest | ActionDescribeDbClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_api.describe_db_clusters2(ActionDescribeDbClustersRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClusters2ErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_api.describe_db_clusters2(ActionDescribeDbClustersRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClusters2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribeDbClusters2ErrorBody](amazon_documentdb/errors/describe_db_clusters2_error.py)&#93;</code>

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
<summary><code>def modify_db_cluster(body: ActionModifyDbClusterRequest | ActionModifyDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_api.modify_db_cluster(ActionModifyDbClusterRequest(db_cluster_identifier="some example string"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyDbClusterErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_api.modify_db_cluster(
        ActionModifyDbClusterRequest(db_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyDbClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ModifyDbClusterErrorBody](amazon_documentdb/errors/modify_db_cluster_error.py)&#93;</code>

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
<summary><code>def restore_db_cluster_from_snapshot(body: ActionRestoreDbClusterFromSnapshotRequest | ActionRestoreDbClusterFromSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_api.restore_db_cluster_from_snapshot(
        ActionRestoreDbClusterFromSnapshotRequest(
            db_cluster_identifier="some example string",
            snapshot_identifier="some example string",
            engine="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RestoreDbClusterFromSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_api.restore_db_cluster_from_snapshot(
        ActionRestoreDbClusterFromSnapshotRequest(
            db_cluster_identifier="some example string",
            snapshot_identifier="some example string",
            engine="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RestoreDbClusterFromSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RestoreDbClusterFromSnapshotErrorBody](amazon_documentdb/errors/restore_db_cluster_from_snapshot_error.py)&#93;</code>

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
<summary><code>def restore_db_cluster_to_point_in_time(body: ActionRestoreDbClusterToPointInTimeRequest | ActionRestoreDbClusterToPointInTimeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_api.restore_db_cluster_to_point_in_time(
        ActionRestoreDbClusterToPointInTimeRequest(
            db_cluster_identifier="some example string", source_db_cluster_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RestoreDbClusterToPointInTimeErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_api.restore_db_cluster_to_point_in_time(
        ActionRestoreDbClusterToPointInTimeRequest(
            db_cluster_identifier="some example string", source_db_cluster_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RestoreDbClusterToPointInTimeErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RestoreDbClusterToPointInTimeErrorBody](amazon_documentdb/errors/restore_db_cluster_to_point_in_time_error.py)&#93;</code>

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
<summary><code>def start_db_cluster(body: ActionStartDbClusterRequest | ActionStartDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_api.start_db_cluster(ActionStartDbClusterRequest(db_cluster_identifier="some example string"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartDbClusterErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_api.start_db_cluster(
        ActionStartDbClusterRequest(db_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartDbClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[StartDbClusterErrorBody](amazon_documentdb/errors/start_db_cluster_error.py)&#93;</code>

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
<summary><code>def stop_db_cluster(body: ActionStopDbClusterRequest | ActionStopDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_api.stop_db_cluster(ActionStopDbClusterRequest(db_cluster_identifier="some example string"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopDbClusterErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_api.stop_db_cluster(
        ActionStopDbClusterRequest(db_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopDbClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[StopDbClusterErrorBody](amazon_documentdb/errors/stop_db_cluster_error.py)&#93;</code>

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
<summary><code>def create_db_cluster_parameter_group(body: ActionCreateDbClusterParameterGroupRequest | ActionCreateDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_parameter_group_api.create_db_cluster_parameter_group(
        ActionCreateDbClusterParameterGroupRequest(
            db_cluster_parameter_group_name="some example string",
            db_parameter_group_family="some example string",
            description="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbClusterParameterGroupErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_parameter_group_api.create_db_cluster_parameter_group(
        ActionCreateDbClusterParameterGroupRequest(
            db_cluster_parameter_group_name="some example string",
            db_parameter_group_family="some example string",
            description="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbClusterParameterGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CreateDbClusterParameterGroupErrorBody](amazon_documentdb/errors/create_db_cluster_parameter_group_error.py)&#93;</code>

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
<summary><code>def delete_db_cluster_parameter_group(body: ActionDeleteDbClusterParameterGroupRequest | ActionDeleteDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_parameter_group_api.delete_db_cluster_parameter_group(
        ActionDeleteDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbClusterParameterGroupErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_parameter_group_api.delete_db_cluster_parameter_group(
        ActionDeleteDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbClusterParameterGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DeleteDbClusterParameterGroupErrorBody](amazon_documentdb/errors/delete_db_cluster_parameter_group_error.py)&#93;</code>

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
<summary><code>def describe_db_cluster_parameter_groups(body: ActionDescribeDbClusterParameterGroupsRequest | ActionDescribeDbClusterParameterGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_parameter_group_api.describe_db_cluster_parameter_groups(
        ActionDescribeDbClusterParameterGroupsRequest()
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClusterParameterGroupsErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_parameter_group_api.describe_db_cluster_parameter_groups(
        ActionDescribeDbClusterParameterGroupsRequest()
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClusterParameterGroupsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribeDbClusterParameterGroupsErrorBody](amazon_documentdb/errors/describe_db_cluster_parameter_groups_error.py)&#93;</code>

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
<summary><code>def modify_db_cluster_parameter_group(body: ActionModifyDbClusterParameterGroupRequest | ActionModifyDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_parameter_group_api.modify_db_cluster_parameter_group(
        ActionModifyDbClusterParameterGroupRequest(
            db_cluster_parameter_group_name="some example string", parameters=[Parameter()]
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyDbClusterParameterGroupErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_parameter_group_api.modify_db_cluster_parameter_group(
        ActionModifyDbClusterParameterGroupRequest(
            db_cluster_parameter_group_name="some example string", parameters=[Parameter()]
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyDbClusterParameterGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ModifyDbClusterParameterGroupErrorBody](amazon_documentdb/errors/modify_db_cluster_parameter_group_error.py)&#93;</code>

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
<summary><code>def reset_db_cluster_parameter_group(body: ActionResetDbClusterParameterGroupRequest | ActionResetDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_parameter_group_api.reset_db_cluster_parameter_group(
        ActionResetDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetDbClusterParameterGroupErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_parameter_group_api.reset_db_cluster_parameter_group(
        ActionResetDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetDbClusterParameterGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ResetDbClusterParameterGroupErrorBody](amazon_documentdb/errors/reset_db_cluster_parameter_group_error.py)&#93;</code>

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
<summary><code>def create_db_cluster_snapshot(body: ActionCreateDbClusterSnapshotRequest | ActionCreateDbClusterSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_snapshot_api.create_db_cluster_snapshot(
        ActionCreateDbClusterSnapshotRequest(
            db_cluster_snapshot_identifier="some example string", db_cluster_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbClusterSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_snapshot_api.create_db_cluster_snapshot(
        ActionCreateDbClusterSnapshotRequest(
            db_cluster_snapshot_identifier="some example string", db_cluster_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbClusterSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CreateDbClusterSnapshotErrorBody](amazon_documentdb/errors/create_db_cluster_snapshot_error.py)&#93;</code>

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
<summary><code>def delete_db_cluster_snapshot(body: ActionDeleteDbClusterSnapshotRequest | ActionDeleteDbClusterSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_snapshot_api.delete_db_cluster_snapshot(
        ActionDeleteDbClusterSnapshotRequest(db_cluster_snapshot_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbClusterSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_snapshot_api.delete_db_cluster_snapshot(
        ActionDeleteDbClusterSnapshotRequest(db_cluster_snapshot_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbClusterSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DeleteDbClusterSnapshotErrorBody](amazon_documentdb/errors/delete_db_cluster_snapshot_error.py)&#93;</code>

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
<summary><code>def describe_db_cluster_snapshots(body: ActionDescribeDbClusterSnapshotsRequest | ActionDescribeDbClusterSnapshotsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_cluster_snapshot_api.describe_db_cluster_snapshots(ActionDescribeDbClusterSnapshotsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClusterSnapshotsErrorBody
```

**Async**

```python
try:
    await async_client.db_cluster_snapshot_api.describe_db_cluster_snapshots(ActionDescribeDbClusterSnapshotsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClusterSnapshotsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribeDbClusterSnapshotsErrorBody](amazon_documentdb/errors/describe_db_cluster_snapshots_error.py)&#93;</code>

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
<summary><code>def create_db_subnet_group(body: ActionCreateDbSubnetGroupRequest | ActionCreateDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_subnet_group_api.create_db_subnet_group(
        ActionCreateDbSubnetGroupRequest(
            db_subnet_group_name="some example string",
            db_subnet_group_description="some example string",
            subnet_ids=["some example string"],
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbSubnetGroupErrorBody
```

**Async**

```python
try:
    await async_client.db_subnet_group_api.create_db_subnet_group(
        ActionCreateDbSubnetGroupRequest(
            db_subnet_group_name="some example string",
            db_subnet_group_description="some example string",
            subnet_ids=["some example string"],
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDbSubnetGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CreateDbSubnetGroupErrorBody](amazon_documentdb/errors/create_db_subnet_group_error.py)&#93;</code>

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
<summary><code>def delete_db_subnet_group(body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_subnet_group_api.delete_db_subnet_group(
        ActionDeleteDbSubnetGroupRequest(db_subnet_group_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbSubnetGroupErrorBody
```

**Async**

```python
try:
    await async_client.db_subnet_group_api.delete_db_subnet_group(
        ActionDeleteDbSubnetGroupRequest(db_subnet_group_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbSubnetGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DeleteDbSubnetGroupErrorBody](amazon_documentdb/errors/delete_db_subnet_group_error.py)&#93;</code>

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
<summary><code>def describe_db_subnet_groups(body: ActionDescribeDbSubnetGroupsRequest | ActionDescribeDbSubnetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_subnet_group_api.describe_db_subnet_groups(ActionDescribeDbSubnetGroupsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbSubnetGroupsErrorBody
```

**Async**

```python
try:
    await async_client.db_subnet_group_api.describe_db_subnet_groups(ActionDescribeDbSubnetGroupsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbSubnetGroupsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribeDbSubnetGroupsErrorBody](amazon_documentdb/errors/describe_db_subnet_groups_error.py)&#93;</code>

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
<summary><code>def modify_db_subnet_group(body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.db_subnet_group_api.modify_db_subnet_group(
        ActionModifyDbSubnetGroupRequest(db_subnet_group_name="some example string", subnet_ids=["some example string"])
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyDbSubnetGroupErrorBody
```

**Async**

```python
try:
    await async_client.db_subnet_group_api.modify_db_subnet_group(
        ActionModifyDbSubnetGroupRequest(db_subnet_group_name="some example string", subnet_ids=["some example string"])
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyDbSubnetGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ModifyDbSubnetGroupErrorBody](amazon_documentdb/errors/modify_db_subnet_group_error.py)&#93;</code>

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
<summary><code>def create_event_subscription(body: ActionCreateEventSubscriptionRequest | ActionCreateEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_subscription_api.create_event_subscription(
        ActionCreateEventSubscriptionRequest(
            subscription_name="some example string", sns_topic_arn="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEventSubscriptionErrorBody
```

**Async**

```python
try:
    await async_client.event_subscription_api.create_event_subscription(
        ActionCreateEventSubscriptionRequest(
            subscription_name="some example string", sns_topic_arn="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEventSubscriptionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CreateEventSubscriptionErrorBody](amazon_documentdb/errors/create_event_subscription_error.py)&#93;</code>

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
<summary><code>def delete_event_subscription(body: ActionDeleteEventSubscriptionRequest | ActionDeleteEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_subscription_api.delete_event_subscription(
        ActionDeleteEventSubscriptionRequest(subscription_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEventSubscriptionErrorBody
```

**Async**

```python
try:
    await async_client.event_subscription_api.delete_event_subscription(
        ActionDeleteEventSubscriptionRequest(subscription_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEventSubscriptionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DeleteEventSubscriptionErrorBody](amazon_documentdb/errors/delete_event_subscription_error.py)&#93;</code>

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
<summary><code>def describe_event_subscriptions(body: ActionDescribeEventSubscriptionsRequest | ActionDescribeEventSubscriptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_subscription_api.describe_event_subscriptions(ActionDescribeEventSubscriptionsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEventSubscriptionsErrorBody
```

**Async**

```python
try:
    await async_client.event_subscription_api.describe_event_subscriptions(ActionDescribeEventSubscriptionsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEventSubscriptionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribeEventSubscriptionsErrorBody](amazon_documentdb/errors/describe_event_subscriptions_error.py)&#93;</code>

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
<summary><code>def modify_event_subscription(body: ActionModifyEventSubscriptionRequest | ActionModifyEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.event_subscription_api.modify_event_subscription(
        ActionModifyEventSubscriptionRequest(subscription_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyEventSubscriptionErrorBody
```

**Async**

```python
try:
    await async_client.event_subscription_api.modify_event_subscription(
        ActionModifyEventSubscriptionRequest(subscription_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyEventSubscriptionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ModifyEventSubscriptionErrorBody](amazon_documentdb/errors/modify_event_subscription_error.py)&#93;</code>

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
<summary><code>def create_global_cluster(body: ActionCreateGlobalClusterRequest | ActionCreateGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.global_cluster_api.create_global_cluster(
        ActionCreateGlobalClusterRequest(global_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGlobalClusterErrorBody
```

**Async**

```python
try:
    await async_client.global_cluster_api.create_global_cluster(
        ActionCreateGlobalClusterRequest(global_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGlobalClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CreateGlobalClusterErrorBody](amazon_documentdb/errors/create_global_cluster_error.py)&#93;</code>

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
<summary><code>def delete_global_cluster(body: ActionDeleteGlobalClusterRequest | ActionDeleteGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.global_cluster_api.delete_global_cluster(
        ActionDeleteGlobalClusterRequest(global_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGlobalClusterErrorBody
```

**Async**

```python
try:
    await async_client.global_cluster_api.delete_global_cluster(
        ActionDeleteGlobalClusterRequest(global_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGlobalClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DeleteGlobalClusterErrorBody](amazon_documentdb/errors/delete_global_cluster_error.py)&#93;</code>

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
<summary><code>def describe_global_clusters(body: ActionDescribeGlobalClustersRequest | ActionDescribeGlobalClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.global_cluster_api.describe_global_clusters(ActionDescribeGlobalClustersRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeGlobalClustersErrorBody
```

**Async**

```python
try:
    await async_client.global_cluster_api.describe_global_clusters(ActionDescribeGlobalClustersRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeGlobalClustersErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribeGlobalClustersErrorBody](amazon_documentdb/errors/describe_global_clusters_error.py)&#93;</code>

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
<summary><code>def modify_global_cluster(body: ActionModifyGlobalClusterRequest | ActionModifyGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.global_cluster_api.modify_global_cluster(
        ActionModifyGlobalClusterRequest(global_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyGlobalClusterErrorBody
```

**Async**

```python
try:
    await async_client.global_cluster_api.modify_global_cluster(
        ActionModifyGlobalClusterRequest(global_cluster_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyGlobalClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ModifyGlobalClusterErrorBody](amazon_documentdb/errors/modify_global_cluster_error.py)&#93;</code>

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
<summary><code>def add_source_identifier_to_subscription(body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.add_source_identifier_to_subscription(
        ActionAddSourceIdentifierToSubscriptionRequest(
            subscription_name="some example string", source_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddSourceIdentifierToSubscriptionErrorBody
```

**Async**

```python
try:
    await async_client.operations.add_source_identifier_to_subscription(
        ActionAddSourceIdentifierToSubscriptionRequest(
            subscription_name="some example string", source_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddSourceIdentifierToSubscriptionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[AddSourceIdentifierToSubscriptionErrorBody](amazon_documentdb/errors/add_source_identifier_to_subscription_error.py)&#93;</code>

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
<summary><code>def apply_pending_maintenance_action(body: ActionApplyPendingMaintenanceActionRequest | ActionApplyPendingMaintenanceActionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.apply_pending_maintenance_action(
        ActionApplyPendingMaintenanceActionRequest(
            resource_identifier="some example string",
            apply_action="some example string",
            opt_in_type="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ApplyPendingMaintenanceActionErrorBody
```

**Async**

```python
try:
    await async_client.operations.apply_pending_maintenance_action(
        ActionApplyPendingMaintenanceActionRequest(
            resource_identifier="some example string",
            apply_action="some example string",
            opt_in_type="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ApplyPendingMaintenanceActionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ApplyPendingMaintenanceActionErrorBody](amazon_documentdb/errors/apply_pending_maintenance_action_error.py)&#93;</code>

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
<summary><code>def apply_pending_maintenance_action1(*, body: PendingActionRequest | PendingActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApplyPendingMaintenanceActionOutput</code></summary>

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
try:
    response = client.operations.apply_pending_maintenance_action1()
    # TODO: Handle 'response' of type ApplyPendingMaintenanceActionOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ApplyPendingMaintenanceAction1ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.apply_pending_maintenance_action1()
    # TODO: Handle 'response' of type ApplyPendingMaintenanceActionOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ApplyPendingMaintenanceAction1ErrorBody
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

**OnSuccess**: <code>[ApplyPendingMaintenanceActionOutput](amazon_documentdb/models/apply_pending_maintenance_action_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ApplyPendingMaintenanceAction1ErrorBody](amazon_documentdb/errors/apply_pending_maintenance_action1_error.py)&#93;</code>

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
<summary><code>def copy_cluster_snapshot(snapshot_arn: str, *, body: ClusterSnapshotCopyRequest | ClusterSnapshotCopyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CopyClusterSnapshotOutput</code></summary>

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
try:
    response = client.operations.copy_cluster_snapshot(
        "some example string", body=ClusterSnapshotCopyRequest(target_snapshot_name="sampleSnapshotName")
    )
    # TODO: Handle 'response' of type CopyClusterSnapshotOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyClusterSnapshotErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.copy_cluster_snapshot(
        "some example string", body=ClusterSnapshotCopyRequest(target_snapshot_name="sampleSnapshotName")
    )
    # TODO: Handle 'response' of type CopyClusterSnapshotOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyClusterSnapshotErrorBody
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

**OnSuccess**: <code>[CopyClusterSnapshotOutput](amazon_documentdb/models/copy_cluster_snapshot_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CopyClusterSnapshotErrorBody](amazon_documentdb/errors/copy_cluster_snapshot_error.py)&#93;</code>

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
<summary><code>def copy_db_cluster_parameter_group(body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.copy_db_cluster_parameter_group(
        ActionCopyDbClusterParameterGroupRequest(
            source_db_cluster_parameter_group_identifier="some example string",
            target_db_cluster_parameter_group_identifier="some example string",
            target_db_cluster_parameter_group_description="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyDbClusterParameterGroupErrorBody
```

**Async**

```python
try:
    await async_client.operations.copy_db_cluster_parameter_group(
        ActionCopyDbClusterParameterGroupRequest(
            source_db_cluster_parameter_group_identifier="some example string",
            target_db_cluster_parameter_group_identifier="some example string",
            target_db_cluster_parameter_group_description="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyDbClusterParameterGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CopyDbClusterParameterGroupErrorBody](amazon_documentdb/errors/copy_db_cluster_parameter_group_error.py)&#93;</code>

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
<summary><code>def copy_db_cluster_snapshot(body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.copy_db_cluster_snapshot(
        ActionCopyDbClusterSnapshotRequest(
            source_db_cluster_snapshot_identifier="some example string",
            target_db_cluster_snapshot_identifier="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyDbClusterSnapshotErrorBody
```

**Async**

```python
try:
    await async_client.operations.copy_db_cluster_snapshot(
        ActionCopyDbClusterSnapshotRequest(
            source_db_cluster_snapshot_identifier="some example string",
            target_db_cluster_snapshot_identifier="some example string",
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CopyDbClusterSnapshotErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[CopyDbClusterSnapshotErrorBody](amazon_documentdb/errors/copy_db_cluster_snapshot_error.py)&#93;</code>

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
<summary><code>def delete_db_instance(body: ActionDeleteDbInstanceRequest | ActionDeleteDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.delete_db_instance(ActionDeleteDbInstanceRequest(db_instance_identifier="some example string"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbInstanceErrorBody
```

**Async**

```python
try:
    await async_client.operations.delete_db_instance(
        ActionDeleteDbInstanceRequest(db_instance_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDbInstanceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DeleteDbInstanceErrorBody](amazon_documentdb/errors/delete_db_instance_error.py)&#93;</code>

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
<summary><code>def describe_certificates(body: ActionDescribeCertificatesRequest | ActionDescribeCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_certificates(ActionDescribeCertificatesRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeCertificatesErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_certificates(ActionDescribeCertificatesRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeCertificatesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribeCertificatesErrorBody](amazon_documentdb/errors/describe_certificates_error.py)&#93;</code>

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
<summary><code>def describe_db_cluster_parameters(body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_db_cluster_parameters(
        ActionDescribeDbClusterParametersRequest(db_cluster_parameter_group_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClusterParametersErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_db_cluster_parameters(
        ActionDescribeDbClusterParametersRequest(db_cluster_parameter_group_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClusterParametersErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribeDbClusterParametersErrorBody](amazon_documentdb/errors/describe_db_cluster_parameters_error.py)&#93;</code>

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
<summary><code>def describe_db_cluster_snapshot_attributes(body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_db_cluster_snapshot_attributes(
        ActionDescribeDbClusterSnapshotAttributesRequest(db_cluster_snapshot_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClusterSnapshotAttributesErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_db_cluster_snapshot_attributes(
        ActionDescribeDbClusterSnapshotAttributesRequest(db_cluster_snapshot_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeDbClusterSnapshotAttributesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribeDbClusterSnapshotAttributesErrorBody](amazon_documentdb/errors/describe_db_cluster_snapshot_attributes_error.py)&#93;</code>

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
<summary><code>def describe_db_engine_versions(body: ActionDescribeDbEngineVersionsRequest | ActionDescribeDbEngineVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_db_engine_versions(ActionDescribeDbEngineVersionsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.operations.describe_db_engine_versions(ActionDescribeDbEngineVersionsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RawError](amazon_documentdb/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_engine_default_cluster_parameters(body: ActionDescribeEngineDefaultClusterParametersRequest | ActionDescribeEngineDefaultClusterParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_engine_default_cluster_parameters(
        ActionDescribeEngineDefaultClusterParametersRequest(db_parameter_group_family="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.operations.describe_engine_default_cluster_parameters(
        ActionDescribeEngineDefaultClusterParametersRequest(db_parameter_group_family="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RawError](amazon_documentdb/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_categories(body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_event_categories(ActionDescribeEventCategoriesRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.operations.describe_event_categories(ActionDescribeEventCategoriesRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RawError](amazon_documentdb/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_events(body: ActionDescribeEventsRequest | ActionDescribeEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_events(ActionDescribeEventsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.operations.describe_events(ActionDescribeEventsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RawError](amazon_documentdb/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_orderable_db_instance_options(body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_orderable_db_instance_options(
        ActionDescribeOrderableDbInstanceOptionsRequest(engine="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.operations.describe_orderable_db_instance_options(
        ActionDescribeOrderableDbInstanceOptionsRequest(engine="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RawError](amazon_documentdb/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_pending_maintenance_actions(body: ActionDescribePendingMaintenanceActionsRequest | ActionDescribePendingMaintenanceActionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_pending_maintenance_actions(ActionDescribePendingMaintenanceActionsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePendingMaintenanceActionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_pending_maintenance_actions(ActionDescribePendingMaintenanceActionsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePendingMaintenanceActionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[DescribePendingMaintenanceActionsErrorBody](amazon_documentdb/errors/describe_pending_maintenance_actions_error.py)&#93;</code>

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
<summary><code>def describe_serverless_v2_platform_versions(body: ActionDescribeServerlessV2PlatformVersionsRequest | ActionDescribeServerlessV2PlatformVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_serverless_v2_platform_versions(ActionDescribeServerlessV2PlatformVersionsRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.operations.describe_serverless_v2_platform_versions(
        ActionDescribeServerlessV2PlatformVersionsRequest()
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RawError](amazon_documentdb/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def failover_db_cluster(body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.failover_db_cluster(ActionFailoverDbClusterRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type FailoverDbClusterErrorBody
```

**Async**

```python
try:
    await async_client.operations.failover_db_cluster(ActionFailoverDbClusterRequest())
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type FailoverDbClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[FailoverDbClusterErrorBody](amazon_documentdb/errors/failover_db_cluster_error.py)&#93;</code>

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
<summary><code>def failover_global_cluster(body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.failover_global_cluster(
        ActionFailoverGlobalClusterRequest(
            global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type FailoverGlobalClusterErrorBody
```

**Async**

```python
try:
    await async_client.operations.failover_global_cluster(
        ActionFailoverGlobalClusterRequest(
            global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type FailoverGlobalClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[FailoverGlobalClusterErrorBody](amazon_documentdb/errors/failover_global_cluster_error.py)&#93;</code>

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
<summary><code>def get_pending_maintenance_action(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetPendingMaintenanceActionOutput</code></summary>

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
try:
    response = client.operations.get_pending_maintenance_action("some example string")
    # TODO: Handle 'response' of type GetPendingMaintenanceActionOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPendingMaintenanceActionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_pending_maintenance_action("some example string")
    # TODO: Handle 'response' of type GetPendingMaintenanceActionOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPendingMaintenanceActionErrorBody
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

**OnSuccess**: <code>[GetPendingMaintenanceActionOutput](amazon_documentdb/models/get_pending_maintenance_action_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[GetPendingMaintenanceActionErrorBody](amazon_documentdb/errors/get_pending_maintenance_action_error.py)&#93;</code>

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
<summary><code>def list_cluster_snapshots2(*, cluster_arn: str | None = None, next_token: str | None = None, max_results: int | None = None, snapshot_type: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListClusterSnapshotsOutput</code></summary>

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
try:
    response = client.operations.list_cluster_snapshots2()
    # TODO: Handle 'response' of type ListClusterSnapshotsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClusterSnapshots2ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_cluster_snapshots2()
    # TODO: Handle 'response' of type ListClusterSnapshotsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClusterSnapshots2ErrorBody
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

**OnSuccess**: <code>[ListClusterSnapshotsOutput](amazon_documentdb/models/list_cluster_snapshots_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ListClusterSnapshots2ErrorBody](amazon_documentdb/errors/list_cluster_snapshots2_error.py)&#93;</code>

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
<summary><code>def list_clusters2(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListClustersOutput</code></summary>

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
try:
    response = client.operations.list_clusters2()
    # TODO: Handle 'response' of type ListClustersOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClusters2ErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_clusters2()
    # TODO: Handle 'response' of type ListClustersOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClusters2ErrorBody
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

**OnSuccess**: <code>[ListClustersOutput](amazon_documentdb/models/list_clusters_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ListClusters2ErrorBody](amazon_documentdb/errors/list_clusters2_error.py)&#93;</code>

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
<summary><code>def list_pending_maintenance_actions(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPendingMaintenanceActionsOutput</code></summary>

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
try:
    response = client.operations.list_pending_maintenance_actions()
    # TODO: Handle 'response' of type ListPendingMaintenanceActionsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPendingMaintenanceActionsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_pending_maintenance_actions()
    # TODO: Handle 'response' of type ListPendingMaintenanceActionsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPendingMaintenanceActionsErrorBody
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

**OnSuccess**: <code>[ListPendingMaintenanceActionsOutput](amazon_documentdb/models/list_pending_maintenance_actions_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ListPendingMaintenanceActionsErrorBody](amazon_documentdb/errors/list_pending_maintenance_actions_error.py)&#93;</code>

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
<summary><code>def modify_db_cluster_snapshot_attribute(body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.modify_db_cluster_snapshot_attribute(
        ActionModifyDbClusterSnapshotAttributeRequest(
            db_cluster_snapshot_identifier="some example string", attribute_name="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyDbClusterSnapshotAttributeErrorBody
```

**Async**

```python
try:
    await async_client.operations.modify_db_cluster_snapshot_attribute(
        ActionModifyDbClusterSnapshotAttributeRequest(
            db_cluster_snapshot_identifier="some example string", attribute_name="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyDbClusterSnapshotAttributeErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ModifyDbClusterSnapshotAttributeErrorBody](amazon_documentdb/errors/modify_db_cluster_snapshot_attribute_error.py)&#93;</code>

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
<summary><code>def modify_db_instance(body: ActionModifyDbInstanceRequest | ActionModifyDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.modify_db_instance(ActionModifyDbInstanceRequest(db_instance_identifier="some example string"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyDbInstanceErrorBody
```

**Async**

```python
try:
    await async_client.operations.modify_db_instance(
        ActionModifyDbInstanceRequest(db_instance_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyDbInstanceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ModifyDbInstanceErrorBody](amazon_documentdb/errors/modify_db_instance_error.py)&#93;</code>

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
<summary><code>def reboot_db_instance(body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.reboot_db_instance(ActionRebootDbInstanceRequest(db_instance_identifier="some example string"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RebootDbInstanceErrorBody
```

**Async**

```python
try:
    await async_client.operations.reboot_db_instance(
        ActionRebootDbInstanceRequest(db_instance_identifier="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RebootDbInstanceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RebootDbInstanceErrorBody](amazon_documentdb/errors/reboot_db_instance_error.py)&#93;</code>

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
<summary><code>def remove_from_global_cluster(body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.remove_from_global_cluster(
        ActionRemoveFromGlobalClusterRequest(
            global_cluster_identifier="some example string", db_cluster_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveFromGlobalClusterErrorBody
```

**Async**

```python
try:
    await async_client.operations.remove_from_global_cluster(
        ActionRemoveFromGlobalClusterRequest(
            global_cluster_identifier="some example string", db_cluster_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveFromGlobalClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RemoveFromGlobalClusterErrorBody](amazon_documentdb/errors/remove_from_global_cluster_error.py)&#93;</code>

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
<summary><code>def remove_source_identifier_from_subscription(body: ActionRemoveSourceIdentifierFromSubscriptionRequest | ActionRemoveSourceIdentifierFromSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.remove_source_identifier_from_subscription(
        ActionRemoveSourceIdentifierFromSubscriptionRequest(
            subscription_name="some example string", source_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveSourceIdentifierFromSubscriptionErrorBody
```

**Async**

```python
try:
    await async_client.operations.remove_source_identifier_from_subscription(
        ActionRemoveSourceIdentifierFromSubscriptionRequest(
            subscription_name="some example string", source_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveSourceIdentifierFromSubscriptionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RemoveSourceIdentifierFromSubscriptionErrorBody](amazon_documentdb/errors/remove_source_identifier_from_subscription_error.py)&#93;</code>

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
<summary><code>def restore_cluster_from_snapshot(snapshot_arn: str, *, body: ClusterSnapshotRestoreRequest | ClusterSnapshotRestoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RestoreClusterFromSnapshotOutput</code></summary>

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
try:
    response = client.operations.restore_cluster_from_snapshot("some example string")
    # TODO: Handle 'response' of type RestoreClusterFromSnapshotOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RestoreClusterFromSnapshotErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.restore_cluster_from_snapshot("some example string")
    # TODO: Handle 'response' of type RestoreClusterFromSnapshotOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RestoreClusterFromSnapshotErrorBody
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

**OnSuccess**: <code>[RestoreClusterFromSnapshotOutput](amazon_documentdb/models/restore_cluster_from_snapshot_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RestoreClusterFromSnapshotErrorBody](amazon_documentdb/errors/restore_cluster_from_snapshot_error.py)&#93;</code>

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
<summary><code>def start_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> StartClusterOutput</code></summary>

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
try:
    response = client.operations.start_cluster("some example string")
    # TODO: Handle 'response' of type StartClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_cluster("some example string")
    # TODO: Handle 'response' of type StartClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartClusterErrorBody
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

**OnSuccess**: <code>[StartClusterOutput](amazon_documentdb/models/start_cluster_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[StartClusterErrorBody](amazon_documentdb/errors/start_cluster_error.py)&#93;</code>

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
<summary><code>def stop_cluster(cluster_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> StopClusterOutput</code></summary>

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
try:
    response = client.operations.stop_cluster("some example string")
    # TODO: Handle 'response' of type StopClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.stop_cluster("some example string")
    # TODO: Handle 'response' of type StopClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopClusterErrorBody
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

**OnSuccess**: <code>[StopClusterOutput](amazon_documentdb/models/stop_cluster_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[StopClusterErrorBody](amazon_documentdb/errors/stop_cluster_error.py)&#93;</code>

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
<summary><code>def switchover_global_cluster(body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.switchover_global_cluster(
        ActionSwitchoverGlobalClusterRequest(
            global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SwitchoverGlobalClusterErrorBody
```

**Async**

```python
try:
    await async_client.operations.switchover_global_cluster(
        ActionSwitchoverGlobalClusterRequest(
            global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
        ),
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SwitchoverGlobalClusterErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[SwitchoverGlobalClusterErrorBody](amazon_documentdb/errors/switchover_global_cluster_error.py)&#93;</code>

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
<summary><code>def add_tags_to_resource(body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tag_api.add_tags_to_resource(
        ActionAddTagsToResourceRequest(resource_name="some example string", tags=[TagModel()])
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTagsToResourceErrorBody
```

**Async**

```python
try:
    await async_client.tag_api.add_tags_to_resource(
        ActionAddTagsToResourceRequest(resource_name="some example string", tags=[TagModel()])
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTagsToResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[AddTagsToResourceErrorBody](amazon_documentdb/errors/add_tags_to_resource_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tag_api.list_tags_for_resource(ActionListTagsForResourceRequest(resource_name="some example string"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.tag_api.list_tags_for_resource(
        ActionListTagsForResourceRequest(resource_name="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_documentdb/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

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
try:
    response = client.tag_api.list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(
        "some example string"
    )
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody
```

**Async**

```python
try:
    response = await async_client.tag_api.list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(
        "some example string"
    )
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody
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

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_documentdb/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody](amazon_documentdb/errors/list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api_error.py)&#93;</code>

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
<summary><code>def remove_tags_from_resource(body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tag_api.remove_tags_from_resource(
        ActionRemoveTagsFromResourceRequest(resource_name="some example string", tag_keys=["some example string"])
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTagsFromResourceErrorBody
```

**Async**

```python
try:
    await async_client.tag_api.remove_tags_from_resource(
        ActionRemoveTagsFromResourceRequest(resource_name="some example string", tag_keys=["some example string"])
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTagsFromResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[RemoveTagsFromResourceErrorBody](amazon_documentdb/errors/remove_tags_from_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tag_api.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tag_api.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_documentdb/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tag_api.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tag_api.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_documentdb/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_documentdb/errors/untag_resource_error.py)&#93;</code>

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

