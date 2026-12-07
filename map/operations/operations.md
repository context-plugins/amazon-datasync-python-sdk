<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_datasync/apis/operations.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.delete_location

- **Route**: `POST /#DeleteLocation`
- **Auth**: `sigv4`
- **Signature**: `def delete_location(x_amz_target: XAmzTargetDeleteLocationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLocationErrorBody]`
- **Error**: `DeleteLocationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLocationOrStr` | `amazon_datasync/models/enums/x_amz_target_delete_location.py` |
| `DeleteLocationErrorBody` | `amazon_datasync/errors/delete_location_error.py` |

### client.operations.delete_task

- **Route**: `POST /#DeleteTask`
- **Auth**: `sigv4`
- **Signature**: `def delete_task(x_amz_target: XAmzTargetDeleteTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTaskErrorBody]`
- **Error**: `DeleteTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTaskOrStr` | `amazon_datasync/models/enums/x_amz_target_delete_task.py` |
| `DeleteTaskErrorBody` | `amazon_datasync/errors/delete_task_error.py` |

### client.operations.describe_location_s3

- **Route**: `POST /#DescribeLocationS3`
- **Auth**: `sigv4`
- **Signature**: `def describe_location_s3(x_amz_target: XAmzTargetAwsDataSyncOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLocationS3ErrorBody]`
- **Error**: `DescribeLocationS3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncOperationsApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_operations_api.py` |
| `DescribeLocationS3ErrorBody` | `amazon_datasync/errors/describe_location_s3_error.py` |

### client.operations.list_locations

- **Route**: `POST /#ListLocations`
- **Auth**: `sigv4`
- **Signature**: `def list_locations(x_amz_target: XAmzTargetListLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLocationsErrorBody]`
- **Error**: `ListLocationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLocationsOrStr` | `amazon_datasync/models/enums/x_amz_target_list_locations.py` |
| `ListLocationsErrorBody` | `amazon_datasync/errors/list_locations_error.py` |

### client.operations.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_datasync/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_datasync/errors/list_tags_for_resource_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_datasync/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_datasync/errors/tag_resource_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_datasync/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_datasync/errors/untag_resource_error.py` |

### client.operations.update_location_s3

- **Route**: `POST /#UpdateLocationS3`
- **Auth**: `sigv4`
- **Signature**: `def update_location_s3(x_amz_target: XAmzTargetUpdateLocationS3OrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLocationS3ErrorBody]`
- **Error**: `UpdateLocationS3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLocationS3OrStr` | `amazon_datasync/models/enums/x_amz_target_update_location_s3.py` |
| `UpdateLocationS3ErrorBody` | `amazon_datasync/errors/update_location_s3_error.py` |

### client.operations.update_task

- **Route**: `POST /#UpdateTask`
- **Auth**: `sigv4`
- **Signature**: `def update_task(x_amz_target: XAmzTargetUpdateTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTaskErrorBody]`
- **Error**: `UpdateTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTaskOrStr` | `amazon_datasync/models/enums/x_amz_target_update_task.py` |
| `UpdateTaskErrorBody` | `amazon_datasync/errors/update_task_error.py` |

