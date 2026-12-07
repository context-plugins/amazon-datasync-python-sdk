<!-- Generated file — do not edit; regenerated with the SDK. -->

# TaskExecution — operations

Accessor: `client.task_execution` · Source: `amazon_datasync/apis/task_execution.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.task_execution.cancel_task_execution

- **Route**: `POST /#CancelTaskExecution`
- **Auth**: `sigv4`
- **Signature**: `def cancel_task_execution(x_amz_target: XAmzTargetAwsDataSyncTaskExecutionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelTaskExecutionErrorBody]`
- **Error**: `CancelTaskExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDataSyncTaskExecutionApiOrStr` | `amazon_datasync/models/enums/x_amz_target_aws_data_sync_task_execution_api.py` |
| `CancelTaskExecutionErrorBody` | `amazon_datasync/errors/cancel_task_execution_error.py` |

### client.task_execution.describe_task_execution

- **Route**: `POST /#DescribeTaskExecution`
- **Auth**: `sigv4`
- **Signature**: `def describe_task_execution(x_amz_target: XAmzTargetDescribeTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTaskExecutionErrorBody]`
- **Error**: `DescribeTaskExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTaskExecutionOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_task_execution.py` |
| `DescribeTaskExecutionErrorBody` | `amazon_datasync/errors/describe_task_execution_error.py` |

### client.task_execution.list_task_executions

- **Route**: `POST /#ListTaskExecutions`
- **Auth**: `sigv4`
- **Signature**: `def list_task_executions(x_amz_target: XAmzTargetListTaskExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTaskExecutionsErrorBody]`
- **Error**: `ListTaskExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTaskExecutionsOrStr` | `amazon_datasync/models/enums/x_amz_target_list_task_executions.py` |
| `ListTaskExecutionsErrorBody` | `amazon_datasync/errors/list_task_executions_error.py` |

### client.task_execution.start_task_execution2

- **Route**: `POST /#StartTaskExecution`
- **Auth**: `sigv4`
- **Signature**: `def start_task_execution2(x_amz_target: XAmzTargetStartTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartTaskExecution2ErrorBody]`
- **Error**: `StartTaskExecution2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartTaskExecutionOrStr` | `amazon_datasync/models/enums/x_amz_target_start_task_execution.py` |
| `StartTaskExecution2ErrorBody` | `amazon_datasync/errors/start_task_execution2_error.py` |

### client.task_execution.update_task_execution

- **Route**: `POST /#UpdateTaskExecution`
- **Auth**: `sigv4`
- **Signature**: `def update_task_execution(x_amz_target: XAmzTargetUpdateTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTaskExecutionErrorBody]`
- **Error**: `UpdateTaskExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTaskExecutionOrStr` | `amazon_datasync/models/enums/x_amz_target_update_task_execution.py` |
| `UpdateTaskExecutionErrorBody` | `amazon_datasync/errors/update_task_execution_error.py` |

