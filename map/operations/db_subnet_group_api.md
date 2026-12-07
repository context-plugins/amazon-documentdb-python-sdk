<!-- Generated file — do not edit; regenerated with the SDK. -->

# DbSubnetGroupApi — operations

Accessor: `client.db_subnet_group_api` · Source: `amazon_documentdb/apis/db_subnet_group_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.db_subnet_group_api.create_db_subnet_group

- **Route**: `POST /?Action=CreateDBSubnetGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_db_subnet_group(body: ActionCreateDbSubnetGroupRequest | ActionCreateDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDbSubnetGroupErrorBody]`
- **Error**: `CreateDbSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateDbSubnetGroupRequest` | `amazon_documentdb/models/action_create_db_subnet_group_request.py` |
| `ActionCreateDbSubnetGroupRequestDict` | `amazon_documentdb/models/action_create_db_subnet_group_request.py` |
| `CreateDbSubnetGroupErrorBody` | `amazon_documentdb/errors/create_db_subnet_group_error.py` |

### client.db_subnet_group_api.delete_db_subnet_group

- **Route**: `POST /?Action=DeleteDBSubnetGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_db_subnet_group(body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDbSubnetGroupErrorBody]`
- **Error**: `DeleteDbSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteDbSubnetGroupRequest` | `amazon_documentdb/models/action_delete_db_subnet_group_request.py` |
| `ActionDeleteDbSubnetGroupRequestDict` | `amazon_documentdb/models/action_delete_db_subnet_group_request.py` |
| `DeleteDbSubnetGroupErrorBody` | `amazon_documentdb/errors/delete_db_subnet_group_error.py` |

### client.db_subnet_group_api.describe_db_subnet_groups

- **Route**: `POST /?Action=DescribeDBSubnetGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_subnet_groups(body: ActionDescribeDbSubnetGroupsRequest | ActionDescribeDbSubnetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbSubnetGroupsErrorBody]`
- **Error**: `DescribeDbSubnetGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbSubnetGroupsRequest` | `amazon_documentdb/models/action_describe_db_subnet_groups_request.py` |
| `ActionDescribeDbSubnetGroupsRequestDict` | `amazon_documentdb/models/action_describe_db_subnet_groups_request.py` |
| `DescribeDbSubnetGroupsErrorBody` | `amazon_documentdb/errors/describe_db_subnet_groups_error.py` |

### client.db_subnet_group_api.modify_db_subnet_group

- **Route**: `POST /?Action=ModifyDBSubnetGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_db_subnet_group(body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyDbSubnetGroupErrorBody]`
- **Error**: `ModifyDbSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyDbSubnetGroupRequest` | `amazon_documentdb/models/action_modify_db_subnet_group_request.py` |
| `ActionModifyDbSubnetGroupRequestDict` | `amazon_documentdb/models/action_modify_db_subnet_group_request.py` |
| `ModifyDbSubnetGroupErrorBody` | `amazon_documentdb/errors/modify_db_subnet_group_error.py` |

