# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonDatasyncClient](amazon_datasync/client.py)

## Agent

> Source: [Agent](amazon_datasync/apis/agent.py)

<details>
<summary><code>def create_agent(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAgentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates an DataSync agent that you deploy in your storage environment. The activation process associates the agent with your Amazon Web Services account. If you haven't deployed an agent yet, see Do I need a DataSync agent?

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent.with_raw_response.create_agent(XAmzTarget.FMRS_SERVICE_CREATE_AGENT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAgentErrorBody
```

**Async**

```python
result = await async_client.agent.with_raw_response.create_agent(XAmzTarget.FMRS_SERVICE_CREATE_AGENT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAgentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_datasync/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateAgentErrorBody](amazon_datasync/errors/create_agent_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAgentErrorBody](amazon_datasync/errors/create_agent_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_agent(x_amz_target: XAmzTargetDeleteAgentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAgentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes an DataSync agent resource from your Amazon Web Services account. Keep in mind that this operation (which can't be undone) doesn't remove the agent's virtual machine (VM) or Amazon EC2 instance from your storage environment. For next steps, you can delete the VM or instance from your storage environment or reuse it to activate a new agent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent.with_raw_response.delete_agent(XAmzTargetDeleteAgent.FMRS_SERVICE_DELETE_AGENT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAgentErrorBody
```

**Async**

```python
result = await async_client.agent.with_raw_response.delete_agent(XAmzTargetDeleteAgent.FMRS_SERVICE_DELETE_AGENT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAgentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAgentOrStr](amazon_datasync/models/enums/x_amz_target_delete_agent.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DeleteAgentErrorBody](amazon_datasync/errors/delete_agent_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAgentErrorBody](amazon_datasync/errors/delete_agent_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_agent(x_amz_target: XAmzTargetDescribeAgentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAgentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about an DataSync agent, such as its name, service endpoint type, and status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent.with_raw_response.describe_agent(XAmzTargetDescribeAgent.FMRS_SERVICE_DESCRIBE_AGENT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAgentErrorBody
```

**Async**

```python
result = await async_client.agent.with_raw_response.describe_agent(XAmzTargetDescribeAgent.FMRS_SERVICE_DESCRIBE_AGENT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAgentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAgentOrStr](amazon_datasync/models/enums/x_amz_target_describe_agent.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeAgentErrorBody](amazon_datasync/errors/describe_agent_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAgentErrorBody](amazon_datasync/errors/describe_agent_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_agents(x_amz_target: XAmzTargetListAgentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAgentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of DataSync agents that belong to an Amazon Web Services account in the Amazon Web Services Region specified in the request. With pagination, you can reduce the number of agents returned in a response. If you get a truncated list of agents in a response, the response contains a marker that you can specify in your next request to fetch the next page of agents.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent.with_raw_response.list_agents(XAmzTargetListAgents.FMRS_SERVICE_LIST_AGENTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAgentsErrorBody
```

**Async**

```python
result = await async_client.agent.with_raw_response.list_agents(XAmzTargetListAgents.FMRS_SERVICE_LIST_AGENTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAgentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAgentsOrStr](amazon_datasync/models/enums/x_amz_target_list_agents.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [ListAgentsErrorBody](amazon_datasync/errors/list_agents_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAgentsErrorBody](amazon_datasync/errors/list_agents_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_agent(x_amz_target: XAmzTargetUpdateAgentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAgentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the name of an DataSync agent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.agent.with_raw_response.update_agent(XAmzTargetUpdateAgent.FMRS_SERVICE_UPDATE_AGENT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAgentErrorBody
```

**Async**

```python
result = await async_client.agent.with_raw_response.update_agent(XAmzTargetUpdateAgent.FMRS_SERVICE_UPDATE_AGENT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAgentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAgentOrStr](amazon_datasync/models/enums/x_amz_target_update_agent.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateAgentErrorBody](amazon_datasync/errors/update_agent_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAgentErrorBody](amazon_datasync/errors/update_agent_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AmazonDatasyncRestApi

> Source: [AmazonDatasyncRestApi](amazon_datasync/apis/amazon_datasync_rest_api.py)

<details>
<summary><code>def create_agent2(x_amz_target: XAmzTargetCreateAgentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAgent2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates an DataSync agent that you deploy in your storage environment. The activation process associates the agent with your Amazon Web Services account. If you haven't deployed an agent yet, see Do I need a DataSync agent?

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_datasync_rest_api.with_raw_response.create_agent2(
    XAmzTargetCreateAgent.FMRS_SERVICE_CREATE_AGENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAgent2ErrorBody
```

**Async**

```python
result = await async_client.amazon_datasync_rest_api.with_raw_response.create_agent2(
    XAmzTargetCreateAgent.FMRS_SERVICE_CREATE_AGENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAgent2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateAgentOrStr](amazon_datasync/models/enums/x_amz_target_create_agent.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateAgent2ErrorBody](amazon_datasync/errors/create_agent2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAgent2ErrorBody](amazon_datasync/errors/create_agent2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_location_s3(x_amz_target: XAmzTargetCreateLocationS3OrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationS3ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transfer location for an Amazon S3 bucket. DataSync can use this location as a source or destination for transferring data. Before you begin, make sure that you read the following topics: Storage class considerations with Amazon S3 locations Evaluating S3 request costs when using DataSync For more information, see Configuring transfers with Amazon S3.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_datasync_rest_api.with_raw_response.create_location_s3(
    XAmzTargetCreateLocationS3.FMRS_SERVICE_CREATE_LOCATION_S3
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationS3ErrorBody
```

**Async**

```python
result = await async_client.amazon_datasync_rest_api.with_raw_response.create_location_s3(
    XAmzTargetCreateLocationS3.FMRS_SERVICE_CREATE_LOCATION_S3
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationS3ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateLocationS3OrStr](amazon_datasync/models/enums/x_amz_target_create_location_s3.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateLocationS3ErrorBody](amazon_datasync/errors/create_location_s3_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationS3ErrorBody](amazon_datasync/errors/create_location_s3_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_task(x_amz_target: XAmzTargetCreateTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures a task, which defines where and how DataSync transfers your data. A task includes a source location, destination location, and transfer options (such as bandwidth limits, scheduling, and more). If you're planning to transfer data to or from an Amazon S3 location, review how DataSync can affect your S3 request charges and the DataSync pricing page before you begin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_datasync_rest_api.with_raw_response.create_task(XAmzTargetCreateTask.FMRS_SERVICE_CREATE_TASK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTaskErrorBody
```

**Async**

```python
result = await async_client.amazon_datasync_rest_api.with_raw_response.create_task(
    XAmzTargetCreateTask.FMRS_SERVICE_CREATE_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateTaskOrStr](amazon_datasync/models/enums/x_amz_target_create_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateTaskErrorBody](amazon_datasync/errors/create_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTaskErrorBody](amazon_datasync/errors/create_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_task(x_amz_target: XAmzTargetDescribeTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides information about a task, which defines where and how DataSync transfers your data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_datasync_rest_api.with_raw_response.describe_task(
    XAmzTargetDescribeTask.FMRS_SERVICE_DESCRIBE_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTaskErrorBody
```

**Async**

```python
result = await async_client.amazon_datasync_rest_api.with_raw_response.describe_task(
    XAmzTargetDescribeTask.FMRS_SERVICE_DESCRIBE_TASK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTaskOrStr](amazon_datasync/models/enums/x_amz_target_describe_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeTaskErrorBody](amazon_datasync/errors/describe_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTaskErrorBody](amazon_datasync/errors/describe_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tasks(x_amz_target: XAmzTargetListTasksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the DataSync tasks you created.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_datasync_rest_api.with_raw_response.list_tasks(XAmzTargetListTasks.FMRS_SERVICE_LIST_TASKS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTasksErrorBody
```

**Async**

```python
result = await async_client.amazon_datasync_rest_api.with_raw_response.list_tasks(
    XAmzTargetListTasks.FMRS_SERVICE_LIST_TASKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTasksOrStr](amazon_datasync/models/enums/x_amz_target_list_tasks.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [ListTasksErrorBody](amazon_datasync/errors/list_tasks_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTasksErrorBody](amazon_datasync/errors/list_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_task_execution(x_amz_target: XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartTaskExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an DataSync transfer task. For each task, you can only run one task execution at a time. There are several steps to a task execution. For more information, see Task execution statuses. If you're planning to transfer data to or from an Amazon S3 location, review how DataSync can affect your S3 request charges and the DataSync pricing page before you begin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_datasync_rest_api.with_raw_response.start_task_execution(
    XAmzTargetAwsDataSyncAmazonDatasyncRestApiApi.FMRS_SERVICE_START_TASK_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTaskExecutionErrorBody
```

**Async**

```python
result = await async_client.amazon_datasync_rest_api.with_raw_response.start_task_execution(
    XAmzTargetAwsDataSyncAmazonDatasyncRestApiApi.FMRS_SERVICE_START_TASK_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTaskExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_amazon_datasync_rest_api_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [StartTaskExecutionErrorBody](amazon_datasync/errors/start_task_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartTaskExecutionErrorBody](amazon_datasync/errors/start_task_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LocationAzureBlob

> Source: [LocationAzureBlob](amazon_datasync/apis/location_azure_blob.py)

<details>
<summary><code>def create_location_azure_blob(x_amz_target: XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationAzureBlobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transfer location for a Microsoft Azure Blob Storage container. DataSync can use this location as a transfer source or destination. You can make transfers with or without a DataSync agent that connects to your container. Before you begin, make sure you know how DataSync accesses Azure Blob Storage and works with access tiers and blob types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_azure_blob.with_raw_response.create_location_azure_blob(
    XAmzTargetAwsDataSyncLocationAzureBlobApi.FMRS_SERVICE_CREATE_LOCATION_AZURE_BLOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationAzureBlobErrorBody
```

**Async**

```python
result = await async_client.location_azure_blob.with_raw_response.create_location_azure_blob(
    XAmzTargetAwsDataSyncLocationAzureBlobApi.FMRS_SERVICE_CREATE_LOCATION_AZURE_BLOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationAzureBlobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_azure_blob_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateLocationAzureBlobErrorBody](amazon_datasync/errors/create_location_azure_blob_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationAzureBlobErrorBody](amazon_datasync/errors/create_location_azure_blob_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_location_azure_blob(x_amz_target: XAmzTargetDescribeLocationAzureBlobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationAzureBlobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about how an DataSync transfer location for Microsoft Azure Blob Storage is configured.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_azure_blob.with_raw_response.describe_location_azure_blob(
    XAmzTargetDescribeLocationAzureBlob.FMRS_SERVICE_DESCRIBE_LOCATION_AZURE_BLOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationAzureBlobErrorBody
```

**Async**

```python
result = await async_client.location_azure_blob.with_raw_response.describe_location_azure_blob(
    XAmzTargetDescribeLocationAzureBlob.FMRS_SERVICE_DESCRIBE_LOCATION_AZURE_BLOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationAzureBlobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLocationAzureBlobOrStr](amazon_datasync/models/enums/x_amz_target_describe_location_azure_blob.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeLocationAzureBlobErrorBody](amazon_datasync/errors/describe_location_azure_blob_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationAzureBlobErrorBody](amazon_datasync/errors/describe_location_azure_blob_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_location_azure_blob(x_amz_target: XAmzTargetUpdateLocationAzureBlobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLocationAzureBlobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the following configurations of the Microsoft Azure Blob Storage transfer location that you're using with DataSync. For more information, see Configuring DataSync transfers with Azure Blob Storage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_azure_blob.with_raw_response.update_location_azure_blob(
    XAmzTargetUpdateLocationAzureBlob.FMRS_SERVICE_UPDATE_LOCATION_AZURE_BLOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationAzureBlobErrorBody
```

**Async**

```python
result = await async_client.location_azure_blob.with_raw_response.update_location_azure_blob(
    XAmzTargetUpdateLocationAzureBlob.FMRS_SERVICE_UPDATE_LOCATION_AZURE_BLOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationAzureBlobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLocationAzureBlobOrStr](amazon_datasync/models/enums/x_amz_target_update_location_azure_blob.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateLocationAzureBlobErrorBody](amazon_datasync/errors/update_location_azure_blob_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLocationAzureBlobErrorBody](amazon_datasync/errors/update_location_azure_blob_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LocationEf

> Source: [LocationEf](amazon_datasync/apis/location_ef.py)

<details>
<summary><code>def create_location_efs(x_amz_target: XAmzTargetAwsDataSyncLocationEfApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationEfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transfer location for an Amazon EFS file system. DataSync can use this location as a source or destination for transferring data. Before you begin, make sure that you understand how DataSync accesses Amazon EFS file systems.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_ef.with_raw_response.create_location_efs(
    XAmzTargetAwsDataSyncLocationEfApi.FMRS_SERVICE_CREATE_LOCATION_EFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationEfsErrorBody
```

**Async**

```python
result = await async_client.location_ef.with_raw_response.create_location_efs(
    XAmzTargetAwsDataSyncLocationEfApi.FMRS_SERVICE_CREATE_LOCATION_EFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationEfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncLocationEfApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_ef_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateLocationEfsErrorBody](amazon_datasync/errors/create_location_efs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationEfsErrorBody](amazon_datasync/errors/create_location_efs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_location_efs(x_amz_target: XAmzTargetDescribeLocationEfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationEfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about how an DataSync transfer location for an Amazon EFS file system is configured.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_ef.with_raw_response.describe_location_efs(
    XAmzTargetDescribeLocationEfs.FMRS_SERVICE_DESCRIBE_LOCATION_EFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationEfsErrorBody
```

**Async**

```python
result = await async_client.location_ef.with_raw_response.describe_location_efs(
    XAmzTargetDescribeLocationEfs.FMRS_SERVICE_DESCRIBE_LOCATION_EFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationEfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLocationEfsOrStr](amazon_datasync/models/enums/x_amz_target_describe_location_efs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeLocationEfsErrorBody](amazon_datasync/errors/describe_location_efs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationEfsErrorBody](amazon_datasync/errors/describe_location_efs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_location_efs(x_amz_target: XAmzTargetUpdateLocationEfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLocationEfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the following configuration parameters of the Amazon EFS transfer location that you're using with DataSync. For more information, see Configuring DataSync transfers with Amazon EFS.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_ef.with_raw_response.update_location_efs(
    XAmzTargetUpdateLocationEfs.FMRS_SERVICE_UPDATE_LOCATION_EFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationEfsErrorBody
```

**Async**

```python
result = await async_client.location_ef.with_raw_response.update_location_efs(
    XAmzTargetUpdateLocationEfs.FMRS_SERVICE_UPDATE_LOCATION_EFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationEfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLocationEfsOrStr](amazon_datasync/models/enums/x_amz_target_update_location_efs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateLocationEfsErrorBody](amazon_datasync/errors/update_location_efs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLocationEfsErrorBody](amazon_datasync/errors/update_location_efs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LocationFsxLustre

> Source: [LocationFsxLustre](amazon_datasync/apis/location_fsx_lustre.py)

<details>
<summary><code>def create_location_fsx_lustre(x_amz_target: XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationFsxLustreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transfer location for an Amazon FSx for Lustre file system. DataSync can use this location as a source or destination for transferring data. Before you begin, make sure that you understand how DataSync accesses FSx for Lustre file systems.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_lustre.with_raw_response.create_location_fsx_lustre(
    XAmzTargetAwsDataSyncLocationFsxLustreApi.FMRS_SERVICE_CREATE_LOCATION_FSX_LUSTRE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationFsxLustreErrorBody
```

**Async**

```python
result = await async_client.location_fsx_lustre.with_raw_response.create_location_fsx_lustre(
    XAmzTargetAwsDataSyncLocationFsxLustreApi.FMRS_SERVICE_CREATE_LOCATION_FSX_LUSTRE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationFsxLustreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_fsx_lustre_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateLocationFsxLustreErrorBody](amazon_datasync/errors/create_location_fsx_lustre_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationFsxLustreErrorBody](amazon_datasync/errors/create_location_fsx_lustre_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_location_fsx_lustre(x_amz_target: XAmzTargetDescribeLocationFsxLustreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationFsxLustreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about how an DataSync transfer location for an Amazon FSx for Lustre file system is configured.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_lustre.with_raw_response.describe_location_fsx_lustre(
    XAmzTargetDescribeLocationFsxLustre.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_LUSTRE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationFsxLustreErrorBody
```

**Async**

```python
result = await async_client.location_fsx_lustre.with_raw_response.describe_location_fsx_lustre(
    XAmzTargetDescribeLocationFsxLustre.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_LUSTRE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationFsxLustreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLocationFsxLustreOrStr](amazon_datasync/models/enums/x_amz_target_describe_location_fsx_lustre.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeLocationFsxLustreErrorBody](amazon_datasync/errors/describe_location_fsx_lustre_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationFsxLustreErrorBody](amazon_datasync/errors/describe_location_fsx_lustre_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_location_fsx_lustre(x_amz_target: XAmzTargetUpdateLocationFsxLustreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLocationFsxLustreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the following configuration parameters of the Amazon FSx for Lustre transfer location that you're using with DataSync. For more information, see Configuring DataSync transfers with FSx for Lustre.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_lustre.with_raw_response.update_location_fsx_lustre(
    XAmzTargetUpdateLocationFsxLustre.FMRS_SERVICE_UPDATE_LOCATION_FSX_LUSTRE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationFsxLustreErrorBody
```

**Async**

```python
result = await async_client.location_fsx_lustre.with_raw_response.update_location_fsx_lustre(
    XAmzTargetUpdateLocationFsxLustre.FMRS_SERVICE_UPDATE_LOCATION_FSX_LUSTRE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationFsxLustreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLocationFsxLustreOrStr](amazon_datasync/models/enums/x_amz_target_update_location_fsx_lustre.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateLocationFsxLustreErrorBody](amazon_datasync/errors/update_location_fsx_lustre_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLocationFsxLustreErrorBody](amazon_datasync/errors/update_location_fsx_lustre_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LocationFsxOntap

> Source: [LocationFsxOntap](amazon_datasync/apis/location_fsx_ontap.py)

<details>
<summary><code>def create_location_fsx_ontap(x_amz_target: XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationFsxOntapErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transfer location for an Amazon FSx for NetApp ONTAP file system. DataSync can use this location as a source or destination for transferring data. Before you begin, make sure that you understand how DataSync accesses FSx for ONTAP file systems.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_ontap.with_raw_response.create_location_fsx_ontap(
    XAmzTargetAwsDataSyncLocationFsxOntapApi.FMRS_SERVICE_CREATE_LOCATION_FSX_ONTAP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationFsxOntapErrorBody
```

**Async**

```python
result = await async_client.location_fsx_ontap.with_raw_response.create_location_fsx_ontap(
    XAmzTargetAwsDataSyncLocationFsxOntapApi.FMRS_SERVICE_CREATE_LOCATION_FSX_ONTAP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationFsxOntapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_fsx_ontap_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateLocationFsxOntapErrorBody](amazon_datasync/errors/create_location_fsx_ontap_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationFsxOntapErrorBody](amazon_datasync/errors/create_location_fsx_ontap_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_location_fsx_ontap(x_amz_target: XAmzTargetDescribeLocationFsxOntapOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationFsxOntapErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about how an DataSync transfer location for an Amazon FSx for NetApp ONTAP file system is configured. If your location uses SMB, the DescribeLocationFsxOntap operation doesn't actually return a Password.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_ontap.with_raw_response.describe_location_fsx_ontap(
    XAmzTargetDescribeLocationFsxOntap.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_ONTAP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationFsxOntapErrorBody
```

**Async**

```python
result = await async_client.location_fsx_ontap.with_raw_response.describe_location_fsx_ontap(
    XAmzTargetDescribeLocationFsxOntap.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_ONTAP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationFsxOntapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLocationFsxOntapOrStr](amazon_datasync/models/enums/x_amz_target_describe_location_fsx_ontap.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeLocationFsxOntapErrorBody](amazon_datasync/errors/describe_location_fsx_ontap_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationFsxOntapErrorBody](amazon_datasync/errors/describe_location_fsx_ontap_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_location_fsx_ontap(x_amz_target: XAmzTargetUpdateLocationFsxOntapOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLocationFsxOntapErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the following configuration parameters of the Amazon FSx for NetApp ONTAP transfer location that you're using with DataSync. For more information, see Configuring DataSync transfers with FSx for ONTAP.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_ontap.with_raw_response.update_location_fsx_ontap(
    XAmzTargetUpdateLocationFsxOntap.FMRS_SERVICE_UPDATE_LOCATION_FSX_ONTAP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationFsxOntapErrorBody
```

**Async**

```python
result = await async_client.location_fsx_ontap.with_raw_response.update_location_fsx_ontap(
    XAmzTargetUpdateLocationFsxOntap.FMRS_SERVICE_UPDATE_LOCATION_FSX_ONTAP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationFsxOntapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLocationFsxOntapOrStr](amazon_datasync/models/enums/x_amz_target_update_location_fsx_ontap.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateLocationFsxOntapErrorBody](amazon_datasync/errors/update_location_fsx_ontap_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLocationFsxOntapErrorBody](amazon_datasync/errors/update_location_fsx_ontap_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LocationFsxOpenZf

> Source: [LocationFsxOpenZf](amazon_datasync/apis/location_fsx_open_zf.py)

<details>
<summary><code>def create_location_fsx_open_zfs(x_amz_target: XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationFsxOpenZfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transfer location for an Amazon FSx for OpenZFS file system. DataSync can use this location as a source or destination for transferring data. Before you begin, make sure that you understand how DataSync accesses FSx for OpenZFS file systems. Request parameters related to SMB aren't supported with the CreateLocationFsxOpenZfs operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_open_zf.with_raw_response.create_location_fsx_open_zfs(
    XAmzTargetAwsDataSyncLocationFsxOpenZfApi.FMRS_SERVICE_CREATE_LOCATION_FSX_OPEN_ZFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationFsxOpenZfsErrorBody
```

**Async**

```python
result = await async_client.location_fsx_open_zf.with_raw_response.create_location_fsx_open_zfs(
    XAmzTargetAwsDataSyncLocationFsxOpenZfApi.FMRS_SERVICE_CREATE_LOCATION_FSX_OPEN_ZFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationFsxOpenZfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_fsx_open_zf_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateLocationFsxOpenZfsErrorBody](amazon_datasync/errors/create_location_fsx_open_zfs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationFsxOpenZfsErrorBody](amazon_datasync/errors/create_location_fsx_open_zfs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_location_fsx_open_zfs(x_amz_target: XAmzTargetDescribeLocationFsxOpenZfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationFsxOpenZfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about how an DataSync transfer location for an Amazon FSx for OpenZFS file system is configured. Response elements related to SMB aren't supported with the DescribeLocationFsxOpenZfs operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_open_zf.with_raw_response.describe_location_fsx_open_zfs(
    XAmzTargetDescribeLocationFsxOpenZfs.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_OPEN_ZFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationFsxOpenZfsErrorBody
```

**Async**

```python
result = await async_client.location_fsx_open_zf.with_raw_response.describe_location_fsx_open_zfs(
    XAmzTargetDescribeLocationFsxOpenZfs.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_OPEN_ZFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationFsxOpenZfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLocationFsxOpenZfsOrStr](amazon_datasync/models/enums/x_amz_target_describe_location_fsx_open_zfs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeLocationFsxOpenZfsErrorBody](amazon_datasync/errors/describe_location_fsx_open_zfs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationFsxOpenZfsErrorBody](amazon_datasync/errors/describe_location_fsx_open_zfs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_location_fsx_open_zfs(x_amz_target: XAmzTargetUpdateLocationFsxOpenZfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLocationFsxOpenZfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the following configuration parameters of the Amazon FSx for OpenZFS transfer location that you're using with DataSync. For more information, see Configuring DataSync transfers with FSx for OpenZFS. Request parameters related to SMB aren't supported with the UpdateLocationFsxOpenZfs operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_open_zf.with_raw_response.update_location_fsx_open_zfs(
    XAmzTargetUpdateLocationFsxOpenZfs.FMRS_SERVICE_UPDATE_LOCATION_FSX_OPEN_ZFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationFsxOpenZfsErrorBody
```

**Async**

```python
result = await async_client.location_fsx_open_zf.with_raw_response.update_location_fsx_open_zfs(
    XAmzTargetUpdateLocationFsxOpenZfs.FMRS_SERVICE_UPDATE_LOCATION_FSX_OPEN_ZFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationFsxOpenZfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLocationFsxOpenZfsOrStr](amazon_datasync/models/enums/x_amz_target_update_location_fsx_open_zfs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateLocationFsxOpenZfsErrorBody](amazon_datasync/errors/update_location_fsx_open_zfs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLocationFsxOpenZfsErrorBody](amazon_datasync/errors/update_location_fsx_open_zfs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LocationFsxWindow

> Source: [LocationFsxWindow](amazon_datasync/apis/location_fsx_window.py)

<details>
<summary><code>def create_location_fsx_windows(x_amz_target: XAmzTargetAwsDataSyncLocationFsxWindowApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationFsxWindowsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transfer location for an Amazon FSx for Windows File Server file system. DataSync can use this location as a source or destination for transferring data. Before you begin, make sure that you understand how DataSync accesses FSx for Windows File Server file systems.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_window.with_raw_response.create_location_fsx_windows(
    XAmzTargetAwsDataSyncLocationFsxWindowApi.FMRS_SERVICE_CREATE_LOCATION_FSX_WINDOWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationFsxWindowsErrorBody
```

**Async**

```python
result = await async_client.location_fsx_window.with_raw_response.create_location_fsx_windows(
    XAmzTargetAwsDataSyncLocationFsxWindowApi.FMRS_SERVICE_CREATE_LOCATION_FSX_WINDOWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationFsxWindowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncLocationFsxWindowApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_fsx_window_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateLocationFsxWindowsErrorBody](amazon_datasync/errors/create_location_fsx_windows_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationFsxWindowsErrorBody](amazon_datasync/errors/create_location_fsx_windows_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_location_fsx_windows(x_amz_target: XAmzTargetDescribeLocationFsxWindowsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationFsxWindowsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about how an DataSync transfer location for an Amazon FSx for Windows File Server file system is configured.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_window.with_raw_response.describe_location_fsx_windows(
    XAmzTargetDescribeLocationFsxWindows.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_WINDOWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationFsxWindowsErrorBody
```

**Async**

```python
result = await async_client.location_fsx_window.with_raw_response.describe_location_fsx_windows(
    XAmzTargetDescribeLocationFsxWindows.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_WINDOWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationFsxWindowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLocationFsxWindowsOrStr](amazon_datasync/models/enums/x_amz_target_describe_location_fsx_windows.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeLocationFsxWindowsErrorBody](amazon_datasync/errors/describe_location_fsx_windows_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationFsxWindowsErrorBody](amazon_datasync/errors/describe_location_fsx_windows_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_location_fsx_windows(x_amz_target: XAmzTargetUpdateLocationFsxWindowsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLocationFsxWindowsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the following configuration parameters of the Amazon FSx for Windows File Server transfer location that you're using with DataSync. For more information, see Configuring DataSync transfers with FSx for Windows File Server.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_fsx_window.with_raw_response.update_location_fsx_windows(
    XAmzTargetUpdateLocationFsxWindows.FMRS_SERVICE_UPDATE_LOCATION_FSX_WINDOWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationFsxWindowsErrorBody
```

**Async**

```python
result = await async_client.location_fsx_window.with_raw_response.update_location_fsx_windows(
    XAmzTargetUpdateLocationFsxWindows.FMRS_SERVICE_UPDATE_LOCATION_FSX_WINDOWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationFsxWindowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLocationFsxWindowsOrStr](amazon_datasync/models/enums/x_amz_target_update_location_fsx_windows.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateLocationFsxWindowsErrorBody](amazon_datasync/errors/update_location_fsx_windows_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLocationFsxWindowsErrorBody](amazon_datasync/errors/update_location_fsx_windows_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LocationHdf

> Source: [LocationHdf](amazon_datasync/apis/location_hdf.py)

<details>
<summary><code>def create_location_hdfs(x_amz_target: XAmzTargetAwsDataSyncLocationHdfApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationHdfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transfer location for a Hadoop Distributed File System (HDFS). DataSync can use this location as a source or destination for transferring data. Before you begin, make sure that you understand how DataSync accesses HDFS clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_hdf.with_raw_response.create_location_hdfs(
    XAmzTargetAwsDataSyncLocationHdfApi.FMRS_SERVICE_CREATE_LOCATION_HDFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationHdfsErrorBody
```

**Async**

```python
result = await async_client.location_hdf.with_raw_response.create_location_hdfs(
    XAmzTargetAwsDataSyncLocationHdfApi.FMRS_SERVICE_CREATE_LOCATION_HDFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationHdfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncLocationHdfApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_hdf_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateLocationHdfsErrorBody](amazon_datasync/errors/create_location_hdfs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationHdfsErrorBody](amazon_datasync/errors/create_location_hdfs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_location_hdfs(x_amz_target: XAmzTargetDescribeLocationHdfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationHdfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about how an DataSync transfer location for a Hadoop Distributed File System (HDFS) is configured.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_hdf.with_raw_response.describe_location_hdfs(
    XAmzTargetDescribeLocationHdfs.FMRS_SERVICE_DESCRIBE_LOCATION_HDFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationHdfsErrorBody
```

**Async**

```python
result = await async_client.location_hdf.with_raw_response.describe_location_hdfs(
    XAmzTargetDescribeLocationHdfs.FMRS_SERVICE_DESCRIBE_LOCATION_HDFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationHdfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLocationHdfsOrStr](amazon_datasync/models/enums/x_amz_target_describe_location_hdfs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeLocationHdfsErrorBody](amazon_datasync/errors/describe_location_hdfs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationHdfsErrorBody](amazon_datasync/errors/describe_location_hdfs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_location_hdfs(x_amz_target: XAmzTargetUpdateLocationHdfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLocationHdfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the following configuration parameters of the Hadoop Distributed File System (HDFS) transfer location that you're using with DataSync. For more information, see Configuring DataSync transfers with an HDFS cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_hdf.with_raw_response.update_location_hdfs(
    XAmzTargetUpdateLocationHdfs.FMRS_SERVICE_UPDATE_LOCATION_HDFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationHdfsErrorBody
```

**Async**

```python
result = await async_client.location_hdf.with_raw_response.update_location_hdfs(
    XAmzTargetUpdateLocationHdfs.FMRS_SERVICE_UPDATE_LOCATION_HDFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationHdfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLocationHdfsOrStr](amazon_datasync/models/enums/x_amz_target_update_location_hdfs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateLocationHdfsErrorBody](amazon_datasync/errors/update_location_hdfs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLocationHdfsErrorBody](amazon_datasync/errors/update_location_hdfs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LocationNf

> Source: [LocationNf](amazon_datasync/apis/location_nf.py)

<details>
<summary><code>def create_location_nfs(x_amz_target: XAmzTargetAwsDataSyncLocationNfApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationNfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transfer location for a Network File System (NFS) file server. DataSync can use this location as a source or destination for transferring data. Before you begin, make sure that you understand how DataSync accesses NFS file servers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_nf.with_raw_response.create_location_nfs(
    XAmzTargetAwsDataSyncLocationNfApi.FMRS_SERVICE_CREATE_LOCATION_NFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationNfsErrorBody
```

**Async**

```python
result = await async_client.location_nf.with_raw_response.create_location_nfs(
    XAmzTargetAwsDataSyncLocationNfApi.FMRS_SERVICE_CREATE_LOCATION_NFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationNfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncLocationNfApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_nf_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateLocationNfsErrorBody](amazon_datasync/errors/create_location_nfs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationNfsErrorBody](amazon_datasync/errors/create_location_nfs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_location_nfs(x_amz_target: XAmzTargetDescribeLocationNfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationNfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about how an DataSync transfer location for a Network File System (NFS) file server is configured.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_nf.with_raw_response.describe_location_nfs(
    XAmzTargetDescribeLocationNfs.FMRS_SERVICE_DESCRIBE_LOCATION_NFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationNfsErrorBody
```

**Async**

```python
result = await async_client.location_nf.with_raw_response.describe_location_nfs(
    XAmzTargetDescribeLocationNfs.FMRS_SERVICE_DESCRIBE_LOCATION_NFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationNfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLocationNfsOrStr](amazon_datasync/models/enums/x_amz_target_describe_location_nfs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeLocationNfsErrorBody](amazon_datasync/errors/describe_location_nfs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationNfsErrorBody](amazon_datasync/errors/describe_location_nfs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_location_nfs(x_amz_target: XAmzTargetUpdateLocationNfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLocationNfsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the following configuration parameters of the Network File System (NFS) transfer location that you're using with DataSync. For more information, see Configuring transfers with an NFS file server.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_nf.with_raw_response.update_location_nfs(
    XAmzTargetUpdateLocationNfs.FMRS_SERVICE_UPDATE_LOCATION_NFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationNfsErrorBody
```

**Async**

```python
result = await async_client.location_nf.with_raw_response.update_location_nfs(
    XAmzTargetUpdateLocationNfs.FMRS_SERVICE_UPDATE_LOCATION_NFS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationNfsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLocationNfsOrStr](amazon_datasync/models/enums/x_amz_target_update_location_nfs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateLocationNfsErrorBody](amazon_datasync/errors/update_location_nfs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLocationNfsErrorBody](amazon_datasync/errors/update_location_nfs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LocationObjectStorage

> Source: [LocationObjectStorage](amazon_datasync/apis/location_object_storage.py)

<details>
<summary><code>def create_location_object_storage(x_amz_target: XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationObjectStorageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transfer location for an object storage system. DataSync can use this location as a source or destination for transferring data. You can make transfers with or without a DataSync agent. Before you begin, make sure that you understand the prerequisites for DataSync to work with object storage systems.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_object_storage.with_raw_response.create_location_object_storage(
    XAmzTargetAwsDataSyncLocationObjectStorageApi.FMRS_SERVICE_CREATE_LOCATION_OBJECT_STORAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationObjectStorageErrorBody
```

**Async**

```python
result = await async_client.location_object_storage.with_raw_response.create_location_object_storage(
    XAmzTargetAwsDataSyncLocationObjectStorageApi.FMRS_SERVICE_CREATE_LOCATION_OBJECT_STORAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationObjectStorageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_object_storage_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateLocationObjectStorageErrorBody](amazon_datasync/errors/create_location_object_storage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationObjectStorageErrorBody](amazon_datasync/errors/create_location_object_storage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_location_object_storage(x_amz_target: XAmzTargetDescribeLocationObjectStorageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationObjectStorageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about how an DataSync transfer location for an object storage system is configured.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_object_storage.with_raw_response.describe_location_object_storage(
    XAmzTargetDescribeLocationObjectStorage.FMRS_SERVICE_DESCRIBE_LOCATION_OBJECT_STORAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationObjectStorageErrorBody
```

**Async**

```python
result = await async_client.location_object_storage.with_raw_response.describe_location_object_storage(
    XAmzTargetDescribeLocationObjectStorage.FMRS_SERVICE_DESCRIBE_LOCATION_OBJECT_STORAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationObjectStorageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLocationObjectStorageOrStr](amazon_datasync/models/enums/x_amz_target_describe_location_object_storage.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeLocationObjectStorageErrorBody](amazon_datasync/errors/describe_location_object_storage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationObjectStorageErrorBody](amazon_datasync/errors/describe_location_object_storage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_location_object_storage(x_amz_target: XAmzTargetUpdateLocationObjectStorageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLocationObjectStorageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the following configuration parameters of the object storage transfer location that you're using with DataSync. For more information, see Configuring DataSync transfers with an object storage system.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_object_storage.with_raw_response.update_location_object_storage(
    XAmzTargetUpdateLocationObjectStorage.FMRS_SERVICE_UPDATE_LOCATION_OBJECT_STORAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationObjectStorageErrorBody
```

**Async**

```python
result = await async_client.location_object_storage.with_raw_response.update_location_object_storage(
    XAmzTargetUpdateLocationObjectStorage.FMRS_SERVICE_UPDATE_LOCATION_OBJECT_STORAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationObjectStorageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLocationObjectStorageOrStr](amazon_datasync/models/enums/x_amz_target_update_location_object_storage.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateLocationObjectStorageErrorBody](amazon_datasync/errors/update_location_object_storage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLocationObjectStorageErrorBody](amazon_datasync/errors/update_location_object_storage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LocationSmb

> Source: [LocationSmb](amazon_datasync/apis/location_smb.py)

<details>
<summary><code>def create_location_smb(x_amz_target: XAmzTargetAwsDataSyncLocationSmbApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationSmbErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transfer location for a Server Message Block (SMB) file server. DataSync can use this location as a source or destination for transferring data. Before you begin, make sure that you understand how DataSync accesses SMB file servers. For more information, see Providing DataSync access to SMB file servers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_smb.with_raw_response.create_location_smb(
    XAmzTargetAwsDataSyncLocationSmbApi.FMRS_SERVICE_CREATE_LOCATION_SMB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationSmbErrorBody
```

**Async**

```python
result = await async_client.location_smb.with_raw_response.create_location_smb(
    XAmzTargetAwsDataSyncLocationSmbApi.FMRS_SERVICE_CREATE_LOCATION_SMB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationSmbErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncLocationSmbApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_location_smb_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CreateLocationSmbErrorBody](amazon_datasync/errors/create_location_smb_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationSmbErrorBody](amazon_datasync/errors/create_location_smb_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_location_smb(x_amz_target: XAmzTargetDescribeLocationSmbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationSmbErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about how an DataSync transfer location for a Server Message Block (SMB) file server is configured.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_smb.with_raw_response.describe_location_smb(
    XAmzTargetDescribeLocationSmb.FMRS_SERVICE_DESCRIBE_LOCATION_SMB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationSmbErrorBody
```

**Async**

```python
result = await async_client.location_smb.with_raw_response.describe_location_smb(
    XAmzTargetDescribeLocationSmb.FMRS_SERVICE_DESCRIBE_LOCATION_SMB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationSmbErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLocationSmbOrStr](amazon_datasync/models/enums/x_amz_target_describe_location_smb.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeLocationSmbErrorBody](amazon_datasync/errors/describe_location_smb_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationSmbErrorBody](amazon_datasync/errors/describe_location_smb_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_location_smb(x_amz_target: XAmzTargetUpdateLocationSmbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLocationSmbErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the following configuration parameters of the Server Message Block (SMB) transfer location that you're using with DataSync. For more information, see Configuring DataSync transfers with an SMB file server.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.location_smb.with_raw_response.update_location_smb(
    XAmzTargetUpdateLocationSmb.FMRS_SERVICE_UPDATE_LOCATION_SMB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationSmbErrorBody
```

**Async**

```python
result = await async_client.location_smb.with_raw_response.update_location_smb(
    XAmzTargetUpdateLocationSmb.FMRS_SERVICE_UPDATE_LOCATION_SMB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationSmbErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLocationSmbOrStr](amazon_datasync/models/enums/x_amz_target_update_location_smb.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateLocationSmbErrorBody](amazon_datasync/errors/update_location_smb_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLocationSmbErrorBody](amazon_datasync/errors/update_location_smb_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_datasync/apis/operations.py)

<details>
<summary><code>def delete_location(x_amz_target: XAmzTargetDeleteLocationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLocationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a transfer location resource from DataSync.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_location(XAmzTargetDeleteLocation.FMRS_SERVICE_DELETE_LOCATION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLocationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_location(
    XAmzTargetDeleteLocation.FMRS_SERVICE_DELETE_LOCATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLocationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLocationOrStr](amazon_datasync/models/enums/x_amz_target_delete_location.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DeleteLocationErrorBody](amazon_datasync/errors/delete_location_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLocationErrorBody](amazon_datasync/errors/delete_location_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_task(x_amz_target: XAmzTargetDeleteTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a transfer task resource from DataSync.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_task(XAmzTargetDeleteTask.FMRS_SERVICE_DELETE_TASK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTaskErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_task(XAmzTargetDeleteTask.FMRS_SERVICE_DELETE_TASK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTaskOrStr](amazon_datasync/models/enums/x_amz_target_delete_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DeleteTaskErrorBody](amazon_datasync/errors/delete_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTaskErrorBody](amazon_datasync/errors/delete_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_location_s3(x_amz_target: XAmzTargetAwsDataSyncOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLocationS3ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about how an DataSync transfer location for an S3 bucket is configured.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_location_s3(
    XAmzTargetAwsDataSyncOperationsApi.FMRS_SERVICE_DESCRIBE_LOCATION_S3
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationS3ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_location_s3(
    XAmzTargetAwsDataSyncOperationsApi.FMRS_SERVICE_DESCRIBE_LOCATION_S3
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLocationS3ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncOperationsApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeLocationS3ErrorBody](amazon_datasync/errors/describe_location_s3_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLocationS3ErrorBody](amazon_datasync/errors/describe_location_s3_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_locations(x_amz_target: XAmzTargetListLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLocationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of source and destination locations. If you have more locations than are returned in a response (that is, the response returns only a truncated list of your agents), the response contains a token that you can specify in your next request to fetch the next page of locations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_locations(XAmzTargetListLocations.FMRS_SERVICE_LIST_LOCATIONS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLocationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_locations(
    XAmzTargetListLocations.FMRS_SERVICE_LIST_LOCATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLocationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLocationsOrStr](amazon_datasync/models/enums/x_amz_target_list_locations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [ListLocationsErrorBody](amazon_datasync/errors/list_locations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLocationsErrorBody](amazon_datasync/errors/list_locations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all the tags associated with an Amazon Web Services resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.FMRS_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.FMRS_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_datasync/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_datasync/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_datasync/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a tag to an Amazon Web Services resource. Tags are key-value pairs that can help you manage, filter, and search for your resources. These include DataSync resources, such as locations, tasks, and task executions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.FMRS_SERVICE_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.FMRS_SERVICE_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_datasync/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [TagResourceErrorBody](amazon_datasync/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_datasync/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from an Amazon Web Services resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(XAmzTargetUntagResource.FMRS_SERVICE_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.FMRS_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_datasync/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_datasync/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_datasync/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_location_s3(x_amz_target: XAmzTargetUpdateLocationS3OrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateLocationS3ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the following configuration parameters of the Amazon S3 transfer location that you're using with DataSync. Before you begin, make sure that you read the following topics: Storage class considerations with Amazon S3 locations Evaluating S3 request costs when using DataSync

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_location_s3(
    XAmzTargetUpdateLocationS3.FMRS_SERVICE_UPDATE_LOCATION_S3
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationS3ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_location_s3(
    XAmzTargetUpdateLocationS3.FMRS_SERVICE_UPDATE_LOCATION_S3
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLocationS3ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateLocationS3OrStr](amazon_datasync/models/enums/x_amz_target_update_location_s3.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateLocationS3ErrorBody](amazon_datasync/errors/update_location_s3_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateLocationS3ErrorBody](amazon_datasync/errors/update_location_s3_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_task(x_amz_target: XAmzTargetUpdateTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration of a task, which defines where and how DataSync transfers your data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_task(XAmzTargetUpdateTask.FMRS_SERVICE_UPDATE_TASK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTaskErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_task(XAmzTargetUpdateTask.FMRS_SERVICE_UPDATE_TASK)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTaskOrStr](amazon_datasync/models/enums/x_amz_target_update_task.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateTaskErrorBody](amazon_datasync/errors/update_task_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTaskErrorBody](amazon_datasync/errors/update_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TaskExecution

> Source: [TaskExecution](amazon_datasync/apis/task_execution.py)

<details>
<summary><code>def cancel_task_execution(x_amz_target: XAmzTargetAwsDataSyncTaskExecutionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelTaskExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops an DataSync task execution that's in progress. The transfer of some files are abruptly interrupted. File contents that're transferred to the destination might be incomplete or inconsistent with the source files. However, if you start a new task execution using the same task and allow it to finish, file content on the destination will be complete and consistent. This applies to other unexpected failures that interrupt a task execution. In all of these cases, DataSync successfully completes the transfer when you start the next task execution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_execution.with_raw_response.cancel_task_execution(
    XAmzTargetAwsDataSyncTaskExecutionApi.FMRS_SERVICE_CANCEL_TASK_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelTaskExecutionErrorBody
```

**Async**

```python
result = await async_client.task_execution.with_raw_response.cancel_task_execution(
    XAmzTargetAwsDataSyncTaskExecutionApi.FMRS_SERVICE_CANCEL_TASK_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelTaskExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsDataSyncTaskExecutionApiOrStr](amazon_datasync/models/enums/x_amz_target_aws_data_sync_task_execution_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [CancelTaskExecutionErrorBody](amazon_datasync/errors/cancel_task_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelTaskExecutionErrorBody](amazon_datasync/errors/cancel_task_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_task_execution(x_amz_target: XAmzTargetDescribeTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTaskExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides information about an execution of your DataSync task. You can use this operation to help monitor the progress of an ongoing data transfer or check the results of the transfer. Some DescribeTaskExecution response elements are only relevant to a specific task mode. For information, see Understanding task mode differences and Understanding data transfer performance counters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_execution.with_raw_response.describe_task_execution(
    XAmzTargetDescribeTaskExecution.FMRS_SERVICE_DESCRIBE_TASK_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTaskExecutionErrorBody
```

**Async**

```python
result = await async_client.task_execution.with_raw_response.describe_task_execution(
    XAmzTargetDescribeTaskExecution.FMRS_SERVICE_DESCRIBE_TASK_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTaskExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTaskExecutionOrStr](amazon_datasync/models/enums/x_amz_target_describe_task_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [DescribeTaskExecutionErrorBody](amazon_datasync/errors/describe_task_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTaskExecutionErrorBody](amazon_datasync/errors/describe_task_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_task_executions(x_amz_target: XAmzTargetListTaskExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTaskExecutionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of executions for an DataSync transfer task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_execution.with_raw_response.list_task_executions(
    XAmzTargetListTaskExecutions.FMRS_SERVICE_LIST_TASK_EXECUTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaskExecutionsErrorBody
```

**Async**

```python
result = await async_client.task_execution.with_raw_response.list_task_executions(
    XAmzTargetListTaskExecutions.FMRS_SERVICE_LIST_TASK_EXECUTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaskExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTaskExecutionsOrStr](amazon_datasync/models/enums/x_amz_target_list_task_executions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [ListTaskExecutionsErrorBody](amazon_datasync/errors/list_task_executions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTaskExecutionsErrorBody](amazon_datasync/errors/list_task_executions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_task_execution2(x_amz_target: XAmzTargetStartTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartTaskExecution2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an DataSync transfer task. For each task, you can only run one task execution at a time. There are several steps to a task execution. For more information, see Task execution statuses. If you're planning to transfer data to or from an Amazon S3 location, review how DataSync can affect your S3 request charges and the DataSync pricing page before you begin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_execution.with_raw_response.start_task_execution2(
    XAmzTargetStartTaskExecution.FMRS_SERVICE_START_TASK_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTaskExecution2ErrorBody
```

**Async**

```python
result = await async_client.task_execution.with_raw_response.start_task_execution2(
    XAmzTargetStartTaskExecution.FMRS_SERVICE_START_TASK_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTaskExecution2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartTaskExecutionOrStr](amazon_datasync/models/enums/x_amz_target_start_task_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [StartTaskExecution2ErrorBody](amazon_datasync/errors/start_task_execution2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartTaskExecution2ErrorBody](amazon_datasync/errors/start_task_execution2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_task_execution(x_amz_target: XAmzTargetUpdateTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTaskExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration of a running DataSync task execution. Currently, the only Option that you can modify with UpdateTaskExecution is BytesPerSecond , which throttles bandwidth for a running or queued task execution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.task_execution.with_raw_response.update_task_execution(
    XAmzTargetUpdateTaskExecution.FMRS_SERVICE_UPDATE_TASK_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTaskExecutionErrorBody
```

**Async**

```python
result = await async_client.task_execution.with_raw_response.update_task_execution(
    XAmzTargetUpdateTaskExecution.FMRS_SERVICE_UPDATE_TASK_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTaskExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTaskExecutionOrStr](amazon_datasync/models/enums/x_amz_target_update_task_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datasync/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datasync/core/results.py)&#91;None, [UpdateTaskExecutionErrorBody](amazon_datasync/errors/update_task_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTaskExecutionErrorBody](amazon_datasync/errors/update_task_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_datasync/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_datasync/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

