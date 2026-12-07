from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr
from .platform import Platform, PlatformDict


class AgentListEntry(SdkBaseModel):
    agent_arn: Optional[str] = Field(default=UNSET, alias="AgentArn")
    """The Amazon Resource Name (ARN) of a DataSync agent."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of an agent."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The status of an agent. If the status is ONLINE, the agent is configured properly and ready to use. If the status
    is OFFLINE, the agent has been out of contact with DataSync for five minutes or longer. This can happen for a few
    reasons. For more information, see What do I do if my agent is offline?"""

    platform: Optional[Platform] = Field(default=UNSET, alias="Platform")


class AgentListEntryDict(TypedDict):
    agent_arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusOrStr]
    platform: NotRequired[PlatformDict]
