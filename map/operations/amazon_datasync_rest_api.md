<!-- Generated file — do not edit; regenerated with the SDK. -->

# AmazonDatasyncRestApi — operations

Accessor: `client.amazon_datasync_rest_api` · Source: `amazon_datasync/apis/amazon_datasync_rest_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amazon_datasync_rest_api.create_agent2

- **Route**: `POST /#CreateAgent`
- **Auth**: `sigv4`
- **Signature**: `def create_agent2(x_amz_target: XAmzTargetCreateAgentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAgent2ErrorBody]`
- **Error**: `CreateAgent2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateAgentOrStr` | `amazon_datasync/models/enums/x_amz_target_create_agent.py` |
| `CreateAgent2ErrorBody` | `amazon_datasync/errors/create_agent2_error.py` |

### client.amazon_datasync_rest_api.create_location_s3

- **Route**: `POST /#CreateLocationS3`
- **Auth**: `sigv4`
- **Signature**: `def create_location_s3(x_amz_target: XAmzTargetCreateLocationS3OrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLocationS3ErrorBody]`
- **Error**: `CreateLocationS3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateLocationS3OrStr` | `amazon_datasync/models/enums/x_amz_target_create_location_s3.py` |
| `CreateLocationS3ErrorBody` | `amazon_datasync/errors/create_location_s3_error.py` |

### client.amazon_datasync_rest_api.create_task

- **Route**: `POST /#CreateTask`
- **Auth**: `sigv4`
- **Signature**: `def create_task(x_amz_target: XAmzTargetCreateTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTaskErrorBody]`
- **Error**: `CreateTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateTaskOrStr` | `amazon_datasync/models/enums/x_amz_target_create_task.py` |
| `CreateTaskErrorBody` | `amazon_datasync/errors/create_task_error.py` |

### client.amazon_datasync_rest_api.describe_task

- **Route**: `POST /#DescribeTask`
- **Auth**: `sigv4`
- **Signature**: `def describe_task(x_amz_target: XAmzTargetDescribeTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTaskErrorBody]`
- **Error**: `DescribeTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTaskOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_task.py` |
| `DescribeTaskErrorBody` | `amazon_datasync/errors/describe_task_error.py` |

### client.amazon_datasync_rest_api.list_tasks

- **Route**: `POST /#ListTasks`
- **Auth**: `sigv4`
- **Signature**: `def list_tasks(x_amz_target: XAmzTargetListTasksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTasksErrorBody]`
- **Error**: `ListTasksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTasksOrStr` | `amazon_datasync/models/enums/x_amz_target_list_tasks.py` |
| `ListTasksErrorBody` | `amazon_datasync/errors/list_tasks_error.py` |

### client.amazon_datasync_rest_api.start_task_execution

- **Route**: `POST /#StartTaskExecution`
- **Auth**: `sigv4`
- **Signature**: `def start_task_execution(x_amz_target: XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartTaskExecutionErrorBody]`
- **Error**: `StartTaskExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_amazon_datasync_rest_api_api.py` |
| `StartTaskExecutionErrorBody` | `amazon_datasync/errors/start_task_execution_error.py` |

