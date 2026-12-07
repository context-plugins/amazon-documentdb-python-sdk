<!-- Generated file — do not edit; regenerated with the SDK. -->

# TagApi — operations

Accessor: `client.tag_api` · Source: `amazon_documentdb/apis/tag_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tag_api.add_tags_to_resource

- **Route**: `POST /?Action=AddTagsToResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_tags_to_resource(body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTagsToResourceErrorBody]`
- **Error**: `AddTagsToResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddTagsToResourceRequest` | `amazon_documentdb/models/action_add_tags_to_resource_request.py` |
| `ActionAddTagsToResourceRequestDict` | `amazon_documentdb/models/action_add_tags_to_resource_request.py` |
| `AddTagsToResourceErrorBody` | `amazon_documentdb/errors/add_tags_to_resource_error.py` |

### client.tag_api.list_tags_for_resource

- **Route**: `POST /?Action=ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListTagsForResourceRequest` | `amazon_documentdb/models/action_list_tags_for_resource_request.py` |
| `ActionListTagsForResourceRequestDict` | `amazon_documentdb/models/action_list_tags_for_resource_request.py` |
| `ListTagsForResourceErrorBody` | `amazon_documentdb/errors/list_tags_for_resource_error.py` |

### client.tag_api.list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api

- **Route**: `GET /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `ListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ListTagsForResourceResponse, ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody]`
- **Error**: `ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceResponse` | `amazon_documentdb/models/list_tags_for_resource_response.py` |
| `ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody` | `amazon_documentdb/errors/list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.tag_api.remove_tags_from_resource

- **Route**: `POST /?Action=RemoveTagsFromResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_tags_from_resource(body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTagsFromResourceErrorBody]`
- **Error**: `RemoveTagsFromResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveTagsFromResourceRequest` | `amazon_documentdb/models/action_remove_tags_from_resource_request.py` |
| `ActionRemoveTagsFromResourceRequestDict` | `amazon_documentdb/models/action_remove_tags_from_resource_request.py` |
| `RemoveTagsFromResourceErrorBody` | `amazon_documentdb/errors/remove_tags_from_resource_error.py` |

### client.tag_api.tag_resource

- **Route**: `POST /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_documentdb/models/tags_request.py` |
| `TagsRequestDict` | `amazon_documentdb/models/tags_request.py` |
| `TagResourceErrorBody` | `amazon_documentdb/errors/tag_resource_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

### client.tag_api.untag_resource

- **Route**: `DELETE /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_document_db_with_mongo_db_compatibility_cluster_api`
- **Signature**: `def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `resourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceErrorBody` | `amazon_documentdb/errors/untag_resource_error.py` |
| `ValidationException` | `amazon_documentdb/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_documentdb/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_documentdb/models/throttling_exception.py` |
| `InternalServerException` | `amazon_documentdb/models/internal_server_exception.py` |

