<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocationHdf — operations

Accessor: `client.location_hdf` · Source: `amazon_datasync/apis/location_hdf.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.location_hdf.create_location_hdfs

- **Route**: `POST /#CreateLocationHdfs`
- **Auth**: `sigv4`
- **Signature**: `def create_location_hdfs(x_amz_target: XAmzTargetAwsDataSyncLocationHdfApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLocationHdfsErrorBody]`
- **Error**: `CreateLocationHdfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncLocationHdfApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_hdf_api.py` |
| `CreateLocationHdfsErrorBody` | `amazon_datasync/errors/create_location_hdfs_error.py` |

### client.location_hdf.describe_location_hdfs

- **Route**: `POST /#DescribeLocationHdfs`
- **Auth**: `sigv4`
- **Signature**: `def describe_location_hdfs(x_amz_target: XAmzTargetDescribeLocationHdfsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLocationHdfsErrorBody]`
- **Error**: `DescribeLocationHdfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLocationHdfsOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_location_hdfs.py` |
| `DescribeLocationHdfsErrorBody` | `amazon_datasync/errors/describe_location_hdfs_error.py` |

### client.location_hdf.update_location_hdfs

- **Route**: `POST /#UpdateLocationHdfs`
- **Auth**: `sigv4`
- **Signature**: `def update_location_hdfs(x_amz_target: XAmzTargetUpdateLocationHdfsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLocationHdfsErrorBody]`
- **Error**: `UpdateLocationHdfsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateLocationHdfsOrStr` | `amazon_datasync/models/enums/x_amz_target_update_location_hdfs.py` |
| `UpdateLocationHdfsErrorBody` | `amazon_datasync/errors/update_location_hdfs_error.py` |

