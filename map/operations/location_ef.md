<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocationEf — operations

Accessor: `client.location_ef` · Source: `amazon_datasync/apis/location_ef.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.location_ef.create_location_efs

- **Route**: `POST /#CreateLocationEfs`
- **Auth**: `sigv4`
- **Signature**: `def create_location_efs(x_amz_target: XAmzTargetAwsDataSyncLocationEfApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLocationEfsErrorBody]`
- **Error**: `CreateLocationEfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncLocationEfApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_ef_api.py` |
| `CreateLocationEfsErrorBody` | `amazon_datasync/errors/create_location_efs_error.py` |

### client.location_ef.describe_location_efs

- **Route**: `POST /#DescribeLocationEfs`
- **Auth**: `sigv4`
- **Signature**: `def describe_location_efs(x_amz_target: XAmzTargetDescribeLocationEfsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLocationEfsErrorBody]`
- **Error**: `DescribeLocationEfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLocationEfsOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_location_efs.py` |
| `DescribeLocationEfsErrorBody` | `amazon_datasync/errors/describe_location_efs_error.py` |

### client.location_ef.update_location_efs

- **Route**: `POST /#UpdateLocationEfs`
- **Auth**: `sigv4`
- **Signature**: `def update_location_efs(x_amz_target: XAmzTargetUpdateLocationEfsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLocationEfsErrorBody]`
- **Error**: `UpdateLocationEfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLocationEfsOrStr` | `amazon_datasync/models/enums/x_amz_target_update_location_efs.py` |
| `UpdateLocationEfsErrorBody` | `amazon_datasync/errors/update_location_efs_error.py` |

