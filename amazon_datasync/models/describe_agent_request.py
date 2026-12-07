from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeAgentRequest(SdkBaseModel):
    agent_arn: str = Field(alias="AgentArn")
    """Specifies the Amazon Resource Name (ARN) of the DataSync agent that you want information about."""


class DescribeAgentRequestDict(TypedDict):
    agent_arn: str
