<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocationFsxOpenZf — operations

Accessor: `client.location_fsx_open_zf` · Source: `amazon_datasync/apis/location_fsx_open_zf.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.location_fsx_open_zf.create_location_fsx_open_zfs

- **Route**: `POST /#CreateLocationFsxOpenZfs`
- **Auth**: `sigv4`
- **Signature**: `def create_location_fsx_open_zfs(x_amz_target: XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLocationFsxOpenZfsErrorBody]`
- **Error**: `CreateLocationFsxOpenZfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_fsx_open_zf_api.py` |
| `CreateLocationFsxOpenZfsErrorBody` | `amazon_datasync/errors/create_location_fsx_open_zfs_error.py` |

### client.location_fsx_open_zf.describe_location_fsx_open_zfs

- **Route**: `POST /#DescribeLocationFsxOpenZfs`
- **Auth**: `sigv4`
- **Signature**: `def describe_location_fsx_open_zfs(x_amz_target: XAmzTargetDescribeLocationFsxOpenZfsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLocationFsxOpenZfsErrorBody]`
- **Error**: `DescribeLocationFsxOpenZfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLocationFsxOpenZfsOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_location_fsx_open_zfs.py` |
| `DescribeLocationFsxOpenZfsErrorBody` | `amazon_datasync/errors/describe_location_fsx_open_zfs_error.py` |

### client.location_fsx_open_zf.update_location_fsx_open_zfs

- **Route**: `POST /#UpdateLocationFsxOpenZfs`
- **Auth**: `sigv4`
- **Signature**: `def update_location_fsx_open_zfs(x_amz_target: XAmzTargetUpdateLocationFsxOpenZfsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLocationFsxOpenZfsErrorBody]`
- **Error**: `UpdateLocationFsxOpenZfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLocationFsxOpenZfsOrStr` | `amazon_datasync/models/enums/x_amz_target_update_location_fsx_open_zfs.py` |
| `UpdateLocationFsxOpenZfsErrorBody` | `amazon_datasync/errors/update_location_fsx_open_zfs_error.py` |

