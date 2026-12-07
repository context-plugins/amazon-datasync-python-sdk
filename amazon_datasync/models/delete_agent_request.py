from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAgentRequest(SdkBaseModel):
    agent_arn: str = Field(alias="AgentArn")
    """The Amazon Resource Name (ARN) of the agent to delete. Use the ListAgents operation to return a list of agents
    for your account and Amazon Web Services Region."""


class DeleteAgentRequestDict(TypedDict):
    agent_arn: str
