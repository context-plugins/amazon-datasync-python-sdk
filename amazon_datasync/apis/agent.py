from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_agent_error import CreateAgentErrorBody, create_agent_error_mapper
from ..errors.delete_agent_error import DeleteAgentErrorBody, delete_agent_error_mapper
from ..errors.describe_agent_error import DescribeAgentErrorBody, describe_agent_error_mapper
from ..errors.list_agents_error import ListAgentsErrorBody, list_agents_error_mapper
from ..errors.update_agent_error import UpdateAgentErrorBody, update_agent_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_agent import XAmzTargetDeleteAgentOrStr
from ..models.enums.x_amz_target_describe_agent import XAmzTargetDescribeAgentOrStr
from ..models.enums.x_amz_target_list_agents import XAmzTargetListAgentsOrStr
from ..models.enums.x_amz_target_update_agent import XAmzTargetUpdateAgentOrStr
from ..server.server import Server


class Agent:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AgentWithRawResponse(client, server, auth)

    def create_agent(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Activates an DataSync agent that you deploy in your storage environment. The activation process associates
        the agent with your Amazon Web Services account. If you haven't deployed an agent yet, see Do I need a DataSync
        agent?

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_agent(x_amz_target, request_options=request_options))

    def delete_agent(
        self, x_amz_target: XAmzTargetDeleteAgentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes an DataSync agent resource from your Amazon Web Services account. Keep in mind that this operation
        (which can't be undone) doesn't remove the agent's virtual machine (VM) or Amazon EC2 instance from your storage
        environment. For next steps, you can delete the VM or instance from your storage environment or reuse it to
        activate a new agent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_agent(x_amz_target, request_options=request_options))

    def describe_agent(
        self, x_amz_target: XAmzTargetDescribeAgentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about an DataSync agent, such as its name, service endpoint type, and status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_agent(x_amz_target, request_options=request_options))

    def list_agents(
        self, x_amz_target: XAmzTargetListAgentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of DataSync agents that belong to an Amazon Web Services account in the Amazon Web Services
        Region specified in the request. With pagination, you can reduce the number of agents returned in a response. If
        you get a truncated list of agents in a response, the response contains a marker that you can specify in your
        next request to fetch the next page of agents.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_agents(x_amz_target, request_options=request_options))

    def update_agent(
        self, x_amz_target: XAmzTargetUpdateAgentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the name of an DataSync agent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_agent(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AgentWithRawResponse:
        return self._with_raw_response


class AsyncAgent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAgentWithRawResponse(client, server, auth)

    async def create_agent(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Activates an DataSync agent that you deploy in your storage environment. The activation process associates
        the agent with your Amazon Web Services account. If you haven't deployed an agent yet, see Do I need a DataSync
        agent?

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_agent(x_amz_target, request_options=request_options))

    async def delete_agent(
        self, x_amz_target: XAmzTargetDeleteAgentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes an DataSync agent resource from your Amazon Web Services account. Keep in mind that this operation
        (which can't be undone) doesn't remove the agent's virtual machine (VM) or Amazon EC2 instance from your storage
        environment. For next steps, you can delete the VM or instance from your storage environment or reuse it to
        activate a new agent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_agent(x_amz_target, request_options=request_options))

    async def describe_agent(
        self, x_amz_target: XAmzTargetDescribeAgentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about an DataSync agent, such as its name, service endpoint type, and status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_agent(x_amz_target, request_options=request_options))

    async def list_agents(
        self, x_amz_target: XAmzTargetListAgentsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of DataSync agents that belong to an Amazon Web Services account in the Amazon Web Services
        Region specified in the request. With pagination, you can reduce the number of agents returned in a response. If
        you get a truncated list of agents in a response, the response contains a marker that you can specify in your
        next request to fetch the next page of agents.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_agents(x_amz_target, request_options=request_options))

    async def update_agent(
        self, x_amz_target: XAmzTargetUpdateAgentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the name of an DataSync agent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_agent(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAgentWithRawResponse:
        return self._with_raw_response


class AgentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_agent(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAgentErrorBody]:
        """Activates an DataSync agent that you deploy in your storage environment. The activation process associates
        the agent with your Amazon Web Services account. If you haven't deployed an agent yet, see Do I need a DataSync
        agent?

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAgent"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_agent_error_mapper,
            request_options=request_options,
        )

    def delete_agent(
        self, x_amz_target: XAmzTargetDeleteAgentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAgentErrorBody]:
        """Removes an DataSync agent resource from your Amazon Web Services account. Keep in mind that this operation
        (which can't be undone) doesn't remove the agent's virtual machine (VM) or Amazon EC2 instance from your storage
        environment. For next steps, you can delete the VM or instance from your storage environment or reuse it to
        activate a new agent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAgent"),
            headers=[
                param[XAmzTargetDeleteAgentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_agent_error_mapper,
            request_options=request_options,
        )

    def describe_agent(
        self, x_amz_target: XAmzTargetDescribeAgentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeAgentErrorBody]:
        """Returns information about an DataSync agent, such as its name, service endpoint type, and status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAgent"),
            headers=[
                param[XAmzTargetDescribeAgentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_agent_error_mapper,
            request_options=request_options,
        )

    def list_agents(
        self, x_amz_target: XAmzTargetListAgentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAgentsErrorBody]:
        """Returns a list of DataSync agents that belong to an Amazon Web Services account in the Amazon Web Services
        Region specified in the request. With pagination, you can reduce the number of agents returned in a response. If
        you get a truncated list of agents in a response, the response contains a marker that you can specify in your
        next request to fetch the next page of agents.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAgents"),
            headers=[
                param[XAmzTargetListAgentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_agents_error_mapper,
            request_options=request_options,
        )

    def update_agent(
        self, x_amz_target: XAmzTargetUpdateAgentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateAgentErrorBody]:
        """Updates the name of an DataSync agent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAgent"),
            headers=[
                param[XAmzTargetUpdateAgentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_agent_error_mapper,
            request_options=request_options,
        )


class AsyncAgentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_agent(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAgentErrorBody]:
        """Activates an DataSync agent that you deploy in your storage environment. The activation process associates
        the agent with your Amazon Web Services account. If you haven't deployed an agent yet, see Do I need a DataSync
        agent?

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAgent"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_agent_error_mapper,
            request_options=request_options,
        )

    async def delete_agent(
        self, x_amz_target: XAmzTargetDeleteAgentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAgentErrorBody]:
        """Removes an DataSync agent resource from your Amazon Web Services account. Keep in mind that this operation
        (which can't be undone) doesn't remove the agent's virtual machine (VM) or Amazon EC2 instance from your storage
        environment. For next steps, you can delete the VM or instance from your storage environment or reuse it to
        activate a new agent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAgent"),
            headers=[
                param[XAmzTargetDeleteAgentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_agent_error_mapper,
            request_options=request_options,
        )

    async def describe_agent(
        self, x_amz_target: XAmzTargetDescribeAgentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeAgentErrorBody]:
        """Returns information about an DataSync agent, such as its name, service endpoint type, and status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAgent"),
            headers=[
                param[XAmzTargetDescribeAgentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_agent_error_mapper,
            request_options=request_options,
        )

    async def list_agents(
        self, x_amz_target: XAmzTargetListAgentsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAgentsErrorBody]:
        """Returns a list of DataSync agents that belong to an Amazon Web Services account in the Amazon Web Services
        Region specified in the request. With pagination, you can reduce the number of agents returned in a response. If
        you get a truncated list of agents in a response, the response contains a marker that you can specify in your
        next request to fetch the next page of agents.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAgents"),
            headers=[
                param[XAmzTargetListAgentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_agents_error_mapper,
            request_options=request_options,
        )

    async def update_agent(
        self, x_amz_target: XAmzTargetUpdateAgentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateAgentErrorBody]:
        """Updates the name of an DataSync agent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAgent"),
            headers=[
                param[XAmzTargetUpdateAgentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_agent_error_mapper,
            request_options=request_options,
        )
