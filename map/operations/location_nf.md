<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocationNf — operations

Accessor: `client.location_nf` · Source: `amazon_datasync/apis/location_nf.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.location_nf.create_location_nfs

- **Route**: `POST /#CreateLocationNfs`
- **Auth**: `sigv4`
- **Signature**: `def create_location_nfs(x_amz_target: XAmzTargetAwsDataSyncLocationNfApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLocationNfsErrorBody]`
- **Error**: `CreateLocationNfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncLocationNfApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_nf_api.py` |
| `CreateLocationNfsErrorBody` | `amazon_datasync/errors/create_location_nfs_error.py` |

### client.location_nf.describe_location_nfs

- **Route**: `POST /#DescribeLocationNfs`
- **Auth**: `sigv4`
- **Signature**: `def describe_location_nfs(x_amz_target: XAmzTargetDescribeLocationNfsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLocationNfsErrorBody]`
- **Error**: `DescribeLocationNfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLocationNfsOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_location_nfs.py` |
| `DescribeLocationNfsErrorBody` | `amazon_datasync/errors/describe_location_nfs_error.py` |

### client.location_nf.update_location_nfs

- **Route**: `POST /#UpdateLocationNfs`
- **Auth**: `sigv4`
- **Signature**: `def update_location_nfs(x_amz_target: XAmzTargetUpdateLocationNfsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLocationNfsErrorBody]`
- **Error**: `UpdateLocationNfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLocationNfsOrStr` | `amazon_datasync/models/enums/x_amz_target_update_location_nfs.py` |
| `UpdateLocationNfsErrorBody` | `amazon_datasync/errors/update_location_nfs_error.py` |

