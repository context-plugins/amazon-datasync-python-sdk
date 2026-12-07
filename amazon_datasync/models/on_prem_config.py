from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OnPremConfig(SdkBaseModel):
    agent_arns: list[str] = Field(alias="AgentArns")
    """The Amazon Resource Names (ARNs) of the DataSync agents that can connect to your NFS file server. You can specify
    more than one agent. For more information, see Using multiple DataSync agents."""


class OnPremConfigDict(TypedDict):
    agent_arns: list[str]
