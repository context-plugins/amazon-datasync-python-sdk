<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocationFsxWindow — operations

Accessor: `client.location_fsx_window` · Source: `amazon_datasync/apis/location_fsx_window.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.location_fsx_window.create_location_fsx_windows

- **Route**: `POST /#CreateLocationFsxWindows`
- **Auth**: `sigv4`
- **Signature**: `def create_location_fsx_windows(x_amz_target: XAmzTargetAwsDataSyncLocationFsxWindowApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLocationFsxWindowsErrorBody]`
- **Error**: `CreateLocationFsxWindowsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncLocationFsxWindowApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_fsx_window_api.py` |
| `CreateLocationFsxWindowsErrorBody` | `amazon_datasync/errors/create_location_fsx_windows_error.py` |

### client.location_fsx_window.describe_location_fsx_windows

- **Route**: `POST /#DescribeLocationFsxWindows`
- **Auth**: `sigv4`
- **Signature**: `def describe_location_fsx_windows(x_amz_target: XAmzTargetDescribeLocationFsxWindowsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLocationFsxWindowsErrorBody]`
- **Error**: `DescribeLocationFsxWindowsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLocationFsxWindowsOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_location_fsx_windows.py` |
| `DescribeLocationFsxWindowsErrorBody` | `amazon_datasync/errors/describe_location_fsx_windows_error.py` |

### client.location_fsx_window.update_location_fsx_windows

- **Route**: `POST /#UpdateLocationFsxWindows`
- **Auth**: `sigv4`
- **Signature**: `def update_location_fsx_windows(x_amz_target: XAmzTargetUpdateLocationFsxWindowsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLocationFsxWindowsErrorBody]`
- **Error**: `UpdateLocationFsxWindowsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLocationFsxWindowsOrStr` | `amazon_datasync/models/enums/x_amz_target_update_location_fsx_windows.py` |
| `UpdateLocationFsxWindowsErrorBody` | `amazon_datasync/errors/update_location_fsx_windows_error.py` |

