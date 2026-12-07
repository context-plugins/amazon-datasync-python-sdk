from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_list_entry import AgentListEntry, AgentListEntryDict


class ListAgentsResponse(SdkBaseModel):
    agents: Optional[list[AgentListEntry]] = Field(default=UNSET, alias="Agents")
    """A list of DataSync agents in your Amazon Web Services account in the Amazon Web Services Region specified in the
    request. The list is ordered by the agents' Amazon Resource Names (ARNs)."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The opaque string that indicates the position to begin the next list of results in the response."""


class ListAgentsResponseDict(TypedDict):
    agents: NotRequired[list[AgentListEntryDict]]
    next_token: NotRequired[str]
