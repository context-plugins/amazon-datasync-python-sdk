from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.endpoint_type import EndpointTypeOrStr
from .enums.status_describe_agent_response import StatusDescribeAgentResponseOrStr
from .platform import Platform, PlatformDict
from .private_link_config import PrivateLinkConfig, PrivateLinkConfigDict


class DescribeAgentResponse(SdkBaseModel):
    agent_arn: Optional[str] = Field(default=UNSET, alias="AgentArn")
    """The ARN of the agent."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the agent."""

    status: Optional[StatusDescribeAgentResponseOrStr] = Field(default=UNSET, alias="Status")
    """The status of the agent. If the status is ONLINE, the agent is configured properly and ready to use. If the
    status is OFFLINE, the agent has been out of contact with DataSync for five minutes or longer. This can happen for a
    few reasons. For more information, see What do I do if my agent is offline?"""

    last_connection_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastConnectionTime")
    """The last time that the agent was communicating with the DataSync service."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that the agent was activated."""

    endpoint_type: Optional[EndpointTypeOrStr] = Field(default=UNSET, alias="EndpointType")
    """The type of service endpoint that your agent is connected to."""

    private_link_config: Optional[PrivateLinkConfig] = Field(default=UNSET, alias="PrivateLinkConfig")
    platform: Optional[Platform] = Field(default=UNSET, alias="Platform")


class DescribeAgentResponseDict(TypedDict):
    agent_arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusDescribeAgentResponseOrStr]
    last_connection_time: NotRequired[RFC3339DateTime]
    creation_time: NotRequired[RFC3339DateTime]
    endpoint_type: NotRequired[EndpointTypeOrStr]
    private_link_config: NotRequired[PrivateLinkConfigDict]
    platform: NotRequired[PlatformDict]
