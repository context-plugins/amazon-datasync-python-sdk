<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocationFsxLustre — operations

Accessor: `client.location_fsx_lustre` · Source: `amazon_datasync/apis/location_fsx_lustre.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.location_fsx_lustre.create_location_fsx_lustre

- **Route**: `POST /#CreateLocationFsxLustre`
- **Auth**: `sigv4`
- **Signature**: `def create_location_fsx_lustre(x_amz_target: XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLocationFsxLustreErrorBody]`
- **Error**: `CreateLocationFsxLustreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_fsx_lustre_api.py` |
| `CreateLocationFsxLustreErrorBody` | `amazon_datasync/errors/create_location_fsx_lustre_error.py` |

### client.location_fsx_lustre.describe_location_fsx_lustre

- **Route**: `POST /#DescribeLocationFsxLustre`
- **Auth**: `sigv4`
- **Signature**: `def describe_location_fsx_lustre(x_amz_target: XAmzTargetDescribeLocationFsxLustreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLocationFsxLustreErrorBody]`
- **Error**: `DescribeLocationFsxLustreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLocationFsxLustreOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_location_fsx_lustre.py` |
| `DescribeLocationFsxLustreErrorBody` | `amazon_datasync/errors/describe_location_fsx_lustre_error.py` |

### client.location_fsx_lustre.update_location_fsx_lustre

- **Route**: `POST /#UpdateLocationFsxLustre`
- **Auth**: `sigv4`
- **Signature**: `def update_location_fsx_lustre(x_amz_target: XAmzTargetUpdateLocationFsxLustreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLocationFsxLustreErrorBody]`
- **Error**: `UpdateLocationFsxLustreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLocationFsxLustreOrStr` | `amazon_datasync/models/enums/x_amz_target_update_location_fsx_lustre.py` |
| `UpdateLocationFsxLustreErrorBody` | `amazon_datasync/errors/update_location_fsx_lustre_error.py` |

