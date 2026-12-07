<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocationObjectStorage — operations

Accessor: `client.location_object_storage` · Source: `amazon_datasync/apis/location_object_storage.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.location_object_storage.create_location_object_storage

- **Route**: `POST /#CreateLocationObjectStorage`
- **Auth**: `sigv4`
- **Signature**: `def create_location_object_storage(x_amz_target: XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLocationObjectStorageErrorBody]`
- **Error**: `CreateLocationObjectStorageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_object_storage_api.py` |
| `CreateLocationObjectStorageErrorBody` | `amazon_datasync/errors/create_location_object_storage_error.py` |

### client.location_object_storage.describe_location_object_storage

- **Route**: `POST /#DescribeLocationObjectStorage`
- **Auth**: `sigv4`
- **Signature**: `def describe_location_object_storage(x_amz_target: XAmzTargetDescribeLocationObjectStorageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLocationObjectStorageErrorBody]`
- **Error**: `DescribeLocationObjectStorageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLocationObjectStorageOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_location_object_storage.py` |
| `DescribeLocationObjectStorageErrorBody` | `amazon_datasync/errors/describe_location_object_storage_error.py` |

### client.location_object_storage.update_location_object_storage

- **Route**: `POST /#UpdateLocationObjectStorage`
- **Auth**: `sigv4`
- **Signature**: `def update_location_object_storage(x_amz_target: XAmzTargetUpdateLocationObjectStorageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLocationObjectStorageErrorBody]`
- **Error**: `UpdateLocationObjectStorageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLocationObjectStorageOrStr` | `amazon_datasync/models/enums/x_amz_target_update_location_object_storage.py` |
| `UpdateLocationObjectStorageErrorBody` | `amazon_datasync/errors/update_location_object_storage_error.py` |

