# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonDatasyncClient](amazon_datasync/client.py)

## Agent

> Source: [Agent](amazon_datasync/apis/agent.py)

<details>
<summary><code>def create_agent(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.agent.create_agent(XAmzTarget.FMRS_SERVICE_CREATE_AGENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAgentErrorBody
```

**Async**

```python
try:
    await async_client.agent.create_agent(XAmzTarget.FMRS_SERVICE_CREATE_AGENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAgentErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateAgentErrorBody](amazon_datasync/errors/create_agent_error.py)&#93;</code>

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
<summary><code>def delete_agent(x_amz_target: XAmzTargetDeleteAgentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.agent.delete_agent(XAmzTargetDeleteAgent.FMRS_SERVICE_DELETE_AGENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAgentErrorBody
```

**Async**

```python
try:
    await async_client.agent.delete_agent(XAmzTargetDeleteAgent.FMRS_SERVICE_DELETE_AGENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAgentErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DeleteAgentErrorBody](amazon_datasync/errors/delete_agent_error.py)&#93;</code>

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
<summary><code>def describe_agent(x_amz_target: XAmzTargetDescribeAgentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.agent.describe_agent(XAmzTargetDescribeAgent.FMRS_SERVICE_DESCRIBE_AGENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAgentErrorBody
```

**Async**

```python
try:
    await async_client.agent.describe_agent(XAmzTargetDescribeAgent.FMRS_SERVICE_DESCRIBE_AGENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAgentErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeAgentErrorBody](amazon_datasync/errors/describe_agent_error.py)&#93;</code>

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
<summary><code>def list_agents(x_amz_target: XAmzTargetListAgentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.agent.list_agents(XAmzTargetListAgents.FMRS_SERVICE_LIST_AGENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAgentsErrorBody
```

**Async**

```python
try:
    await async_client.agent.list_agents(XAmzTargetListAgents.FMRS_SERVICE_LIST_AGENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAgentsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[ListAgentsErrorBody](amazon_datasync/errors/list_agents_error.py)&#93;</code>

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
<summary><code>def update_agent(x_amz_target: XAmzTargetUpdateAgentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.agent.update_agent(XAmzTargetUpdateAgent.FMRS_SERVICE_UPDATE_AGENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAgentErrorBody
```

**Async**

```python
try:
    await async_client.agent.update_agent(XAmzTargetUpdateAgent.FMRS_SERVICE_UPDATE_AGENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAgentErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateAgentErrorBody](amazon_datasync/errors/update_agent_error.py)&#93;</code>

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
<summary><code>def create_agent2(x_amz_target: XAmzTargetCreateAgentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.amazon_datasync_rest_api.create_agent2(XAmzTargetCreateAgent.FMRS_SERVICE_CREATE_AGENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAgent2ErrorBody
```

**Async**

```python
try:
    await async_client.amazon_datasync_rest_api.create_agent2(XAmzTargetCreateAgent.FMRS_SERVICE_CREATE_AGENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAgent2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateAgent2ErrorBody](amazon_datasync/errors/create_agent2_error.py)&#93;</code>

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
<summary><code>def create_location_s3(x_amz_target: XAmzTargetCreateLocationS3OrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.amazon_datasync_rest_api.create_location_s3(XAmzTargetCreateLocationS3.FMRS_SERVICE_CREATE_LOCATION_S3)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationS3ErrorBody
```

**Async**

```python
try:
    await async_client.amazon_datasync_rest_api.create_location_s3(
        XAmzTargetCreateLocationS3.FMRS_SERVICE_CREATE_LOCATION_S3
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationS3ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateLocationS3ErrorBody](amazon_datasync/errors/create_location_s3_error.py)&#93;</code>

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
<summary><code>def create_task(x_amz_target: XAmzTargetCreateTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.amazon_datasync_rest_api.create_task(XAmzTargetCreateTask.FMRS_SERVICE_CREATE_TASK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTaskErrorBody
```

**Async**

```python
try:
    await async_client.amazon_datasync_rest_api.create_task(XAmzTargetCreateTask.FMRS_SERVICE_CREATE_TASK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTaskErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateTaskErrorBody](amazon_datasync/errors/create_task_error.py)&#93;</code>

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
<summary><code>def describe_task(x_amz_target: XAmzTargetDescribeTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.amazon_datasync_rest_api.describe_task(XAmzTargetDescribeTask.FMRS_SERVICE_DESCRIBE_TASK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeTaskErrorBody
```

**Async**

```python
try:
    await async_client.amazon_datasync_rest_api.describe_task(XAmzTargetDescribeTask.FMRS_SERVICE_DESCRIBE_TASK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeTaskErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeTaskErrorBody](amazon_datasync/errors/describe_task_error.py)&#93;</code>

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
<summary><code>def list_tasks(x_amz_target: XAmzTargetListTasksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.amazon_datasync_rest_api.list_tasks(XAmzTargetListTasks.FMRS_SERVICE_LIST_TASKS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTasksErrorBody
```

**Async**

```python
try:
    await async_client.amazon_datasync_rest_api.list_tasks(XAmzTargetListTasks.FMRS_SERVICE_LIST_TASKS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTasksErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[ListTasksErrorBody](amazon_datasync/errors/list_tasks_error.py)&#93;</code>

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
<summary><code>def start_task_execution(x_amz_target: XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.amazon_datasync_rest_api.start_task_execution(
        XAmzTargetAwsDataSyncAmazonDatasyncRestApiApi.FMRS_SERVICE_START_TASK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartTaskExecutionErrorBody
```

**Async**

```python
try:
    await async_client.amazon_datasync_rest_api.start_task_execution(
        XAmzTargetAwsDataSyncAmazonDatasyncRestApiApi.FMRS_SERVICE_START_TASK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartTaskExecutionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[StartTaskExecutionErrorBody](amazon_datasync/errors/start_task_execution_error.py)&#93;</code>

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
<summary><code>def create_location_azure_blob(x_amz_target: XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_azure_blob.create_location_azure_blob(
        XAmzTargetAwsDataSyncLocationAzureBlobApi.FMRS_SERVICE_CREATE_LOCATION_AZURE_BLOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationAzureBlobErrorBody
```

**Async**

```python
try:
    await async_client.location_azure_blob.create_location_azure_blob(
        XAmzTargetAwsDataSyncLocationAzureBlobApi.FMRS_SERVICE_CREATE_LOCATION_AZURE_BLOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationAzureBlobErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateLocationAzureBlobErrorBody](amazon_datasync/errors/create_location_azure_blob_error.py)&#93;</code>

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
<summary><code>def describe_location_azure_blob(x_amz_target: XAmzTargetDescribeLocationAzureBlobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_azure_blob.describe_location_azure_blob(
        XAmzTargetDescribeLocationAzureBlob.FMRS_SERVICE_DESCRIBE_LOCATION_AZURE_BLOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationAzureBlobErrorBody
```

**Async**

```python
try:
    await async_client.location_azure_blob.describe_location_azure_blob(
        XAmzTargetDescribeLocationAzureBlob.FMRS_SERVICE_DESCRIBE_LOCATION_AZURE_BLOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationAzureBlobErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeLocationAzureBlobErrorBody](amazon_datasync/errors/describe_location_azure_blob_error.py)&#93;</code>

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
<summary><code>def update_location_azure_blob(x_amz_target: XAmzTargetUpdateLocationAzureBlobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_azure_blob.update_location_azure_blob(
        XAmzTargetUpdateLocationAzureBlob.FMRS_SERVICE_UPDATE_LOCATION_AZURE_BLOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationAzureBlobErrorBody
```

**Async**

```python
try:
    await async_client.location_azure_blob.update_location_azure_blob(
        XAmzTargetUpdateLocationAzureBlob.FMRS_SERVICE_UPDATE_LOCATION_AZURE_BLOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationAzureBlobErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateLocationAzureBlobErrorBody](amazon_datasync/errors/update_location_azure_blob_error.py)&#93;</code>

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
<summary><code>def create_location_efs(x_amz_target: XAmzTargetAwsDataSyncLocationEfApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_ef.create_location_efs(XAmzTargetAwsDataSyncLocationEfApi.FMRS_SERVICE_CREATE_LOCATION_EFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationEfsErrorBody
```

**Async**

```python
try:
    await async_client.location_ef.create_location_efs(
        XAmzTargetAwsDataSyncLocationEfApi.FMRS_SERVICE_CREATE_LOCATION_EFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationEfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateLocationEfsErrorBody](amazon_datasync/errors/create_location_efs_error.py)&#93;</code>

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
<summary><code>def describe_location_efs(x_amz_target: XAmzTargetDescribeLocationEfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_ef.describe_location_efs(XAmzTargetDescribeLocationEfs.FMRS_SERVICE_DESCRIBE_LOCATION_EFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationEfsErrorBody
```

**Async**

```python
try:
    await async_client.location_ef.describe_location_efs(
        XAmzTargetDescribeLocationEfs.FMRS_SERVICE_DESCRIBE_LOCATION_EFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationEfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeLocationEfsErrorBody](amazon_datasync/errors/describe_location_efs_error.py)&#93;</code>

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
<summary><code>def update_location_efs(x_amz_target: XAmzTargetUpdateLocationEfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_ef.update_location_efs(XAmzTargetUpdateLocationEfs.FMRS_SERVICE_UPDATE_LOCATION_EFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationEfsErrorBody
```

**Async**

```python
try:
    await async_client.location_ef.update_location_efs(XAmzTargetUpdateLocationEfs.FMRS_SERVICE_UPDATE_LOCATION_EFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationEfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateLocationEfsErrorBody](amazon_datasync/errors/update_location_efs_error.py)&#93;</code>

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
<summary><code>def create_location_fsx_lustre(x_amz_target: XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_lustre.create_location_fsx_lustre(
        XAmzTargetAwsDataSyncLocationFsxLustreApi.FMRS_SERVICE_CREATE_LOCATION_FSX_LUSTRE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationFsxLustreErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_lustre.create_location_fsx_lustre(
        XAmzTargetAwsDataSyncLocationFsxLustreApi.FMRS_SERVICE_CREATE_LOCATION_FSX_LUSTRE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationFsxLustreErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateLocationFsxLustreErrorBody](amazon_datasync/errors/create_location_fsx_lustre_error.py)&#93;</code>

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
<summary><code>def describe_location_fsx_lustre(x_amz_target: XAmzTargetDescribeLocationFsxLustreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_lustre.describe_location_fsx_lustre(
        XAmzTargetDescribeLocationFsxLustre.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_LUSTRE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationFsxLustreErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_lustre.describe_location_fsx_lustre(
        XAmzTargetDescribeLocationFsxLustre.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_LUSTRE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationFsxLustreErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeLocationFsxLustreErrorBody](amazon_datasync/errors/describe_location_fsx_lustre_error.py)&#93;</code>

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
<summary><code>def update_location_fsx_lustre(x_amz_target: XAmzTargetUpdateLocationFsxLustreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_lustre.update_location_fsx_lustre(
        XAmzTargetUpdateLocationFsxLustre.FMRS_SERVICE_UPDATE_LOCATION_FSX_LUSTRE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationFsxLustreErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_lustre.update_location_fsx_lustre(
        XAmzTargetUpdateLocationFsxLustre.FMRS_SERVICE_UPDATE_LOCATION_FSX_LUSTRE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationFsxLustreErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateLocationFsxLustreErrorBody](amazon_datasync/errors/update_location_fsx_lustre_error.py)&#93;</code>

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
<summary><code>def create_location_fsx_ontap(x_amz_target: XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_ontap.create_location_fsx_ontap(
        XAmzTargetAwsDataSyncLocationFsxOntapApi.FMRS_SERVICE_CREATE_LOCATION_FSX_ONTAP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationFsxOntapErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_ontap.create_location_fsx_ontap(
        XAmzTargetAwsDataSyncLocationFsxOntapApi.FMRS_SERVICE_CREATE_LOCATION_FSX_ONTAP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationFsxOntapErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateLocationFsxOntapErrorBody](amazon_datasync/errors/create_location_fsx_ontap_error.py)&#93;</code>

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
<summary><code>def describe_location_fsx_ontap(x_amz_target: XAmzTargetDescribeLocationFsxOntapOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_ontap.describe_location_fsx_ontap(
        XAmzTargetDescribeLocationFsxOntap.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_ONTAP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationFsxOntapErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_ontap.describe_location_fsx_ontap(
        XAmzTargetDescribeLocationFsxOntap.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_ONTAP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationFsxOntapErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeLocationFsxOntapErrorBody](amazon_datasync/errors/describe_location_fsx_ontap_error.py)&#93;</code>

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
<summary><code>def update_location_fsx_ontap(x_amz_target: XAmzTargetUpdateLocationFsxOntapOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_ontap.update_location_fsx_ontap(
        XAmzTargetUpdateLocationFsxOntap.FMRS_SERVICE_UPDATE_LOCATION_FSX_ONTAP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationFsxOntapErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_ontap.update_location_fsx_ontap(
        XAmzTargetUpdateLocationFsxOntap.FMRS_SERVICE_UPDATE_LOCATION_FSX_ONTAP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationFsxOntapErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateLocationFsxOntapErrorBody](amazon_datasync/errors/update_location_fsx_ontap_error.py)&#93;</code>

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
<summary><code>def create_location_fsx_open_zfs(x_amz_target: XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_open_zf.create_location_fsx_open_zfs(
        XAmzTargetAwsDataSyncLocationFsxOpenZfApi.FMRS_SERVICE_CREATE_LOCATION_FSX_OPEN_ZFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationFsxOpenZfsErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_open_zf.create_location_fsx_open_zfs(
        XAmzTargetAwsDataSyncLocationFsxOpenZfApi.FMRS_SERVICE_CREATE_LOCATION_FSX_OPEN_ZFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationFsxOpenZfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateLocationFsxOpenZfsErrorBody](amazon_datasync/errors/create_location_fsx_open_zfs_error.py)&#93;</code>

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
<summary><code>def describe_location_fsx_open_zfs(x_amz_target: XAmzTargetDescribeLocationFsxOpenZfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_open_zf.describe_location_fsx_open_zfs(
        XAmzTargetDescribeLocationFsxOpenZfs.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_OPEN_ZFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationFsxOpenZfsErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_open_zf.describe_location_fsx_open_zfs(
        XAmzTargetDescribeLocationFsxOpenZfs.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_OPEN_ZFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationFsxOpenZfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeLocationFsxOpenZfsErrorBody](amazon_datasync/errors/describe_location_fsx_open_zfs_error.py)&#93;</code>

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
<summary><code>def update_location_fsx_open_zfs(x_amz_target: XAmzTargetUpdateLocationFsxOpenZfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_open_zf.update_location_fsx_open_zfs(
        XAmzTargetUpdateLocationFsxOpenZfs.FMRS_SERVICE_UPDATE_LOCATION_FSX_OPEN_ZFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationFsxOpenZfsErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_open_zf.update_location_fsx_open_zfs(
        XAmzTargetUpdateLocationFsxOpenZfs.FMRS_SERVICE_UPDATE_LOCATION_FSX_OPEN_ZFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationFsxOpenZfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateLocationFsxOpenZfsErrorBody](amazon_datasync/errors/update_location_fsx_open_zfs_error.py)&#93;</code>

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
<summary><code>def create_location_fsx_windows(x_amz_target: XAmzTargetAwsDataSyncLocationFsxWindowApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_window.create_location_fsx_windows(
        XAmzTargetAwsDataSyncLocationFsxWindowApi.FMRS_SERVICE_CREATE_LOCATION_FSX_WINDOWS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationFsxWindowsErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_window.create_location_fsx_windows(
        XAmzTargetAwsDataSyncLocationFsxWindowApi.FMRS_SERVICE_CREATE_LOCATION_FSX_WINDOWS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationFsxWindowsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateLocationFsxWindowsErrorBody](amazon_datasync/errors/create_location_fsx_windows_error.py)&#93;</code>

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
<summary><code>def describe_location_fsx_windows(x_amz_target: XAmzTargetDescribeLocationFsxWindowsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_window.describe_location_fsx_windows(
        XAmzTargetDescribeLocationFsxWindows.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_WINDOWS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationFsxWindowsErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_window.describe_location_fsx_windows(
        XAmzTargetDescribeLocationFsxWindows.FMRS_SERVICE_DESCRIBE_LOCATION_FSX_WINDOWS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationFsxWindowsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeLocationFsxWindowsErrorBody](amazon_datasync/errors/describe_location_fsx_windows_error.py)&#93;</code>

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
<summary><code>def update_location_fsx_windows(x_amz_target: XAmzTargetUpdateLocationFsxWindowsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_fsx_window.update_location_fsx_windows(
        XAmzTargetUpdateLocationFsxWindows.FMRS_SERVICE_UPDATE_LOCATION_FSX_WINDOWS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationFsxWindowsErrorBody
```

**Async**

```python
try:
    await async_client.location_fsx_window.update_location_fsx_windows(
        XAmzTargetUpdateLocationFsxWindows.FMRS_SERVICE_UPDATE_LOCATION_FSX_WINDOWS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationFsxWindowsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateLocationFsxWindowsErrorBody](amazon_datasync/errors/update_location_fsx_windows_error.py)&#93;</code>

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
<summary><code>def create_location_hdfs(x_amz_target: XAmzTargetAwsDataSyncLocationHdfApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_hdf.create_location_hdfs(XAmzTargetAwsDataSyncLocationHdfApi.FMRS_SERVICE_CREATE_LOCATION_HDFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationHdfsErrorBody
```

**Async**

```python
try:
    await async_client.location_hdf.create_location_hdfs(
        XAmzTargetAwsDataSyncLocationHdfApi.FMRS_SERVICE_CREATE_LOCATION_HDFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationHdfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateLocationHdfsErrorBody](amazon_datasync/errors/create_location_hdfs_error.py)&#93;</code>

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
<summary><code>def describe_location_hdfs(x_amz_target: XAmzTargetDescribeLocationHdfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_hdf.describe_location_hdfs(XAmzTargetDescribeLocationHdfs.FMRS_SERVICE_DESCRIBE_LOCATION_HDFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationHdfsErrorBody
```

**Async**

```python
try:
    await async_client.location_hdf.describe_location_hdfs(
        XAmzTargetDescribeLocationHdfs.FMRS_SERVICE_DESCRIBE_LOCATION_HDFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationHdfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeLocationHdfsErrorBody](amazon_datasync/errors/describe_location_hdfs_error.py)&#93;</code>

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
<summary><code>def update_location_hdfs(x_amz_target: XAmzTargetUpdateLocationHdfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_hdf.update_location_hdfs(XAmzTargetUpdateLocationHdfs.FMRS_SERVICE_UPDATE_LOCATION_HDFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationHdfsErrorBody
```

**Async**

```python
try:
    await async_client.location_hdf.update_location_hdfs(XAmzTargetUpdateLocationHdfs.FMRS_SERVICE_UPDATE_LOCATION_HDFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationHdfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateLocationHdfsErrorBody](amazon_datasync/errors/update_location_hdfs_error.py)&#93;</code>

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
<summary><code>def create_location_nfs(x_amz_target: XAmzTargetAwsDataSyncLocationNfApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_nf.create_location_nfs(XAmzTargetAwsDataSyncLocationNfApi.FMRS_SERVICE_CREATE_LOCATION_NFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationNfsErrorBody
```

**Async**

```python
try:
    await async_client.location_nf.create_location_nfs(
        XAmzTargetAwsDataSyncLocationNfApi.FMRS_SERVICE_CREATE_LOCATION_NFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationNfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateLocationNfsErrorBody](amazon_datasync/errors/create_location_nfs_error.py)&#93;</code>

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
<summary><code>def describe_location_nfs(x_amz_target: XAmzTargetDescribeLocationNfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_nf.describe_location_nfs(XAmzTargetDescribeLocationNfs.FMRS_SERVICE_DESCRIBE_LOCATION_NFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationNfsErrorBody
```

**Async**

```python
try:
    await async_client.location_nf.describe_location_nfs(
        XAmzTargetDescribeLocationNfs.FMRS_SERVICE_DESCRIBE_LOCATION_NFS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationNfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeLocationNfsErrorBody](amazon_datasync/errors/describe_location_nfs_error.py)&#93;</code>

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
<summary><code>def update_location_nfs(x_amz_target: XAmzTargetUpdateLocationNfsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_nf.update_location_nfs(XAmzTargetUpdateLocationNfs.FMRS_SERVICE_UPDATE_LOCATION_NFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationNfsErrorBody
```

**Async**

```python
try:
    await async_client.location_nf.update_location_nfs(XAmzTargetUpdateLocationNfs.FMRS_SERVICE_UPDATE_LOCATION_NFS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationNfsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateLocationNfsErrorBody](amazon_datasync/errors/update_location_nfs_error.py)&#93;</code>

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
<summary><code>def create_location_object_storage(x_amz_target: XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_object_storage.create_location_object_storage(
        XAmzTargetAwsDataSyncLocationObjectStorageApi.FMRS_SERVICE_CREATE_LOCATION_OBJECT_STORAGE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationObjectStorageErrorBody
```

**Async**

```python
try:
    await async_client.location_object_storage.create_location_object_storage(
        XAmzTargetAwsDataSyncLocationObjectStorageApi.FMRS_SERVICE_CREATE_LOCATION_OBJECT_STORAGE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationObjectStorageErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateLocationObjectStorageErrorBody](amazon_datasync/errors/create_location_object_storage_error.py)&#93;</code>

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
<summary><code>def describe_location_object_storage(x_amz_target: XAmzTargetDescribeLocationObjectStorageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_object_storage.describe_location_object_storage(
        XAmzTargetDescribeLocationObjectStorage.FMRS_SERVICE_DESCRIBE_LOCATION_OBJECT_STORAGE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationObjectStorageErrorBody
```

**Async**

```python
try:
    await async_client.location_object_storage.describe_location_object_storage(
        XAmzTargetDescribeLocationObjectStorage.FMRS_SERVICE_DESCRIBE_LOCATION_OBJECT_STORAGE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationObjectStorageErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeLocationObjectStorageErrorBody](amazon_datasync/errors/describe_location_object_storage_error.py)&#93;</code>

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
<summary><code>def update_location_object_storage(x_amz_target: XAmzTargetUpdateLocationObjectStorageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_object_storage.update_location_object_storage(
        XAmzTargetUpdateLocationObjectStorage.FMRS_SERVICE_UPDATE_LOCATION_OBJECT_STORAGE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationObjectStorageErrorBody
```

**Async**

```python
try:
    await async_client.location_object_storage.update_location_object_storage(
        XAmzTargetUpdateLocationObjectStorage.FMRS_SERVICE_UPDATE_LOCATION_OBJECT_STORAGE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationObjectStorageErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateLocationObjectStorageErrorBody](amazon_datasync/errors/update_location_object_storage_error.py)&#93;</code>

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
<summary><code>def create_location_smb(x_amz_target: XAmzTargetAwsDataSyncLocationSmbApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_smb.create_location_smb(XAmzTargetAwsDataSyncLocationSmbApi.FMRS_SERVICE_CREATE_LOCATION_SMB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationSmbErrorBody
```

**Async**

```python
try:
    await async_client.location_smb.create_location_smb(
        XAmzTargetAwsDataSyncLocationSmbApi.FMRS_SERVICE_CREATE_LOCATION_SMB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLocationSmbErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CreateLocationSmbErrorBody](amazon_datasync/errors/create_location_smb_error.py)&#93;</code>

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
<summary><code>def describe_location_smb(x_amz_target: XAmzTargetDescribeLocationSmbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_smb.describe_location_smb(XAmzTargetDescribeLocationSmb.FMRS_SERVICE_DESCRIBE_LOCATION_SMB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationSmbErrorBody
```

**Async**

```python
try:
    await async_client.location_smb.describe_location_smb(
        XAmzTargetDescribeLocationSmb.FMRS_SERVICE_DESCRIBE_LOCATION_SMB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationSmbErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeLocationSmbErrorBody](amazon_datasync/errors/describe_location_smb_error.py)&#93;</code>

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
<summary><code>def update_location_smb(x_amz_target: XAmzTargetUpdateLocationSmbOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.location_smb.update_location_smb(XAmzTargetUpdateLocationSmb.FMRS_SERVICE_UPDATE_LOCATION_SMB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationSmbErrorBody
```

**Async**

```python
try:
    await async_client.location_smb.update_location_smb(XAmzTargetUpdateLocationSmb.FMRS_SERVICE_UPDATE_LOCATION_SMB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationSmbErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateLocationSmbErrorBody](amazon_datasync/errors/update_location_smb_error.py)&#93;</code>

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
<summary><code>def delete_location(x_amz_target: XAmzTargetDeleteLocationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.delete_location(XAmzTargetDeleteLocation.FMRS_SERVICE_DELETE_LOCATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLocationErrorBody
```

**Async**

```python
try:
    await async_client.operations.delete_location(XAmzTargetDeleteLocation.FMRS_SERVICE_DELETE_LOCATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLocationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DeleteLocationErrorBody](amazon_datasync/errors/delete_location_error.py)&#93;</code>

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
<summary><code>def delete_task(x_amz_target: XAmzTargetDeleteTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.delete_task(XAmzTargetDeleteTask.FMRS_SERVICE_DELETE_TASK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTaskErrorBody
```

**Async**

```python
try:
    await async_client.operations.delete_task(XAmzTargetDeleteTask.FMRS_SERVICE_DELETE_TASK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTaskErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DeleteTaskErrorBody](amazon_datasync/errors/delete_task_error.py)&#93;</code>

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
<summary><code>def describe_location_s3(x_amz_target: XAmzTargetAwsDataSyncOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_location_s3(XAmzTargetAwsDataSyncOperationsApi.FMRS_SERVICE_DESCRIBE_LOCATION_S3)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationS3ErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_location_s3(
        XAmzTargetAwsDataSyncOperationsApi.FMRS_SERVICE_DESCRIBE_LOCATION_S3
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLocationS3ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeLocationS3ErrorBody](amazon_datasync/errors/describe_location_s3_error.py)&#93;</code>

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
<summary><code>def list_locations(x_amz_target: XAmzTargetListLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_locations(XAmzTargetListLocations.FMRS_SERVICE_LIST_LOCATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLocationsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_locations(XAmzTargetListLocations.FMRS_SERVICE_LIST_LOCATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLocationsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[ListLocationsErrorBody](amazon_datasync/errors/list_locations_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_tags_for_resource(XAmzTargetListTagsForResource.FMRS_SERVICE_LIST_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_tags_for_resource(
        XAmzTargetListTagsForResource.FMRS_SERVICE_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_datasync/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.tag_resource(XAmzTargetTagResource.FMRS_SERVICE_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.tag_resource(XAmzTargetTagResource.FMRS_SERVICE_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_datasync/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.untag_resource(XAmzTargetUntagResource.FMRS_SERVICE_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.untag_resource(XAmzTargetUntagResource.FMRS_SERVICE_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_datasync/errors/untag_resource_error.py)&#93;</code>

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
<summary><code>def update_location_s3(x_amz_target: XAmzTargetUpdateLocationS3OrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.update_location_s3(XAmzTargetUpdateLocationS3.FMRS_SERVICE_UPDATE_LOCATION_S3)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationS3ErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_location_s3(XAmzTargetUpdateLocationS3.FMRS_SERVICE_UPDATE_LOCATION_S3)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLocationS3ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateLocationS3ErrorBody](amazon_datasync/errors/update_location_s3_error.py)&#93;</code>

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
<summary><code>def update_task(x_amz_target: XAmzTargetUpdateTaskOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.update_task(XAmzTargetUpdateTask.FMRS_SERVICE_UPDATE_TASK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTaskErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_task(XAmzTargetUpdateTask.FMRS_SERVICE_UPDATE_TASK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTaskErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateTaskErrorBody](amazon_datasync/errors/update_task_error.py)&#93;</code>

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
<summary><code>def cancel_task_execution(x_amz_target: XAmzTargetAwsDataSyncTaskExecutionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.task_execution.cancel_task_execution(
        XAmzTargetAwsDataSyncTaskExecutionApi.FMRS_SERVICE_CANCEL_TASK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelTaskExecutionErrorBody
```

**Async**

```python
try:
    await async_client.task_execution.cancel_task_execution(
        XAmzTargetAwsDataSyncTaskExecutionApi.FMRS_SERVICE_CANCEL_TASK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelTaskExecutionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[CancelTaskExecutionErrorBody](amazon_datasync/errors/cancel_task_execution_error.py)&#93;</code>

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
<summary><code>def describe_task_execution(x_amz_target: XAmzTargetDescribeTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.task_execution.describe_task_execution(XAmzTargetDescribeTaskExecution.FMRS_SERVICE_DESCRIBE_TASK_EXECUTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeTaskExecutionErrorBody
```

**Async**

```python
try:
    await async_client.task_execution.describe_task_execution(
        XAmzTargetDescribeTaskExecution.FMRS_SERVICE_DESCRIBE_TASK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeTaskExecutionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[DescribeTaskExecutionErrorBody](amazon_datasync/errors/describe_task_execution_error.py)&#93;</code>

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
<summary><code>def list_task_executions(x_amz_target: XAmzTargetListTaskExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.task_execution.list_task_executions(XAmzTargetListTaskExecutions.FMRS_SERVICE_LIST_TASK_EXECUTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTaskExecutionsErrorBody
```

**Async**

```python
try:
    await async_client.task_execution.list_task_executions(
        XAmzTargetListTaskExecutions.FMRS_SERVICE_LIST_TASK_EXECUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTaskExecutionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[ListTaskExecutionsErrorBody](amazon_datasync/errors/list_task_executions_error.py)&#93;</code>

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
<summary><code>def start_task_execution2(x_amz_target: XAmzTargetStartTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.task_execution.start_task_execution2(XAmzTargetStartTaskExecution.FMRS_SERVICE_START_TASK_EXECUTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartTaskExecution2ErrorBody
```

**Async**

```python
try:
    await async_client.task_execution.start_task_execution2(
        XAmzTargetStartTaskExecution.FMRS_SERVICE_START_TASK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartTaskExecution2ErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[StartTaskExecution2ErrorBody](amazon_datasync/errors/start_task_execution2_error.py)&#93;</code>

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
<summary><code>def update_task_execution(x_amz_target: XAmzTargetUpdateTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.task_execution.update_task_execution(XAmzTargetUpdateTaskExecution.FMRS_SERVICE_UPDATE_TASK_EXECUTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTaskExecutionErrorBody
```

**Async**

```python
try:
    await async_client.task_execution.update_task_execution(
        XAmzTargetUpdateTaskExecution.FMRS_SERVICE_UPDATE_TASK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTaskExecutionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_datasync/core/exceptions.py)&#91;[UpdateTaskExecutionErrorBody](amazon_datasync/errors/update_task_execution_error.py)&#93;</code>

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

