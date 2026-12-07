from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateAgentRequest(SdkBaseModel):
    agent_arn: str = Field(alias="AgentArn")
    """The Amazon Resource Name (ARN) of the agent to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name that you want to use to configure the agent."""


class UpdateAgentRequestDict(TypedDict):
    agent_arn: str
    name: NotRequired[str]
