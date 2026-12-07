<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocationFsxOntap — operations

Accessor: `client.location_fsx_ontap` · Source: `amazon_datasync/apis/location_fsx_ontap.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.location_fsx_ontap.create_location_fsx_ontap

- **Route**: `POST /#CreateLocationFsxOntap`
- **Auth**: `sigv4`
- **Signature**: `def create_location_fsx_ontap(x_amz_target: XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLocationFsxOntapErrorBody]`
- **Error**: `CreateLocationFsxOntapErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_fsx_ontap_api.py` |
| `CreateLocationFsxOntapErrorBody` | `amazon_datasync/errors/create_location_fsx_ontap_error.py` |

### client.location_fsx_ontap.describe_location_fsx_ontap

- **Route**: `POST /#DescribeLocationFsxOntap`
- **Auth**: `sigv4`
- **Signature**: `def describe_location_fsx_ontap(x_amz_target: XAmzTargetDescribeLocationFsxOntapOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLocationFsxOntapErrorBody]`
- **Error**: `DescribeLocationFsxOntapErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLocationFsxOntapOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_location_fsx_ontap.py` |
| `DescribeLocationFsxOntapErrorBody` | `amazon_datasync/errors/describe_location_fsx_ontap_error.py` |

### client.location_fsx_ontap.update_location_fsx_ontap

- **Route**: `POST /#UpdateLocationFsxOntap`
- **Auth**: `sigv4`
- **Signature**: `def update_location_fsx_ontap(x_amz_target: XAmzTargetUpdateLocationFsxOntapOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLocationFsxOntapErrorBody]`
- **Error**: `UpdateLocationFsxOntapErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLocationFsxOntapOrStr` | `amazon_datasync/models/enums/x_amz_target_update_location_fsx_ontap.py` |
| `UpdateLocationFsxOntapErrorBody` | `amazon_datasync/errors/update_location_fsx_ontap_error.py` |

