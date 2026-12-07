<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocationAzureBlob — operations

Accessor: `client.location_azure_blob` · Source: `amazon_datasync/apis/location_azure_blob.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.location_azure_blob.create_location_azure_blob

- **Route**: `POST /#CreateLocationAzureBlob`
- **Auth**: `sigv4`
- **Signature**: `def create_location_azure_blob(x_amz_target: XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLocationAzureBlobErrorBody]`
- **Error**: `CreateLocationAzureBlobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_azure_blob_api.py` |
| `CreateLocationAzureBlobErrorBody` | `amazon_datasync/errors/create_location_azure_blob_error.py` |

### client.location_azure_blob.describe_location_azure_blob

- **Route**: `POST /#DescribeLocationAzureBlob`
- **Auth**: `sigv4`
- **Signature**: `def describe_location_azure_blob(x_amz_target: XAmzTargetDescribeLocationAzureBlobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLocationAzureBlobErrorBody]`
- **Error**: `DescribeLocationAzureBlobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLocationAzureBlobOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_location_azure_blob.py` |
| `DescribeLocationAzureBlobErrorBody` | `amazon_datasync/errors/describe_location_azure_blob_error.py` |

### client.location_azure_blob.update_location_azure_blob

- **Route**: `POST /#UpdateLocationAzureBlob`
- **Auth**: `sigv4`
- **Signature**: `def update_location_azure_blob(x_amz_target: XAmzTargetUpdateLocationAzureBlobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLocationAzureBlobErrorBody]`
- **Error**: `UpdateLocationAzureBlobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLocationAzureBlobOrStr` | `amazon_datasync/models/enums/x_amz_target_update_location_azure_blob.py` |
| `UpdateLocationAzureBlobErrorBody` | `amazon_datasync/errors/update_location_azure_blob_error.py` |

