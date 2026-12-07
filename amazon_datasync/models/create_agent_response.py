from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateAgentResponse(SdkBaseModel):
    agent_arn: Optional[str] = Field(default=UNSET, alias="AgentArn")
    """The ARN of the agent that you just activated. Use the ListAgents operation to return a list of agents in your
    Amazon Web Services account and Amazon Web Services Region."""


class CreateAgentResponseDict(TypedDict):
    agent_arn: NotRequired[str]
