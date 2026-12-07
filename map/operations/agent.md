<!-- Generated file — do not edit; regenerated with the SDK. -->

# Agent — operations

Accessor: `client.agent` · Source: `amazon_datasync/apis/agent.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.agent.create_agent

- **Route**: `POST /#CreateAgent`
- **Auth**: `sigv4`
- **Signature**: `def create_agent(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAgentErrorBody]`
- **Error**: `CreateAgentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_datasync/models/enums/x_amz_target.py` |
| `CreateAgentErrorBody` | `amazon_datasync/errors/create_agent_error.py` |

### client.agent.delete_agent

- **Route**: `POST /#DeleteAgent`
- **Auth**: `sigv4`
- **Signature**: `def delete_agent(x_amz_target: XAmzTargetDeleteAgentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAgentErrorBody]`
- **Error**: `DeleteAgentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAgentOrStr` | `amazon_datasync/models/enums/x_amz_target_delete_agent.py` |
| `DeleteAgentErrorBody` | `amazon_datasync/errors/delete_agent_error.py` |

### client.agent.describe_agent

- **Route**: `POST /#DescribeAgent`
- **Auth**: `sigv4`
- **Signature**: `def describe_agent(x_amz_target: XAmzTargetDescribeAgentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAgentErrorBody]`
- **Error**: `DescribeAgentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAgentOrStr` | `amazon_datasync/models/enums/x_amz_target_describe_agent.py` |
| `DescribeAgentErrorBody` | `amazon_datasync/errors/describe_agent_error.py` |

### client.agent.list_agents

- **Route**: `POST /#ListAgents`
- **Auth**: `sigv4`
- **Signature**: `def list_agents(x_amz_target: XAmzTargetListAgentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAgentsErrorBody]`
- **Error**: `ListAgentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAgentsOrStr` | `amazon_datasync/models/enums/x_amz_target_list_agents.py` |
| `ListAgentsErrorBody` | `amazon_datasync/errors/list_agents_error.py` |

### client.agent.update_agent

- **Route**: `POST /#UpdateAgent`
- **Auth**: `sigv4`
- **Signature**: `def update_agent(x_amz_target: XAmzTargetUpdateAgentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAgentErrorBody]`
- **Error**: `UpdateAgentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAgentOrStr` | `amazon_datasync/models/enums/x_amz_target_update_agent.py` |
| `UpdateAgentErrorBody` | `amazon_datasync/errors/update_agent_error.py` |

