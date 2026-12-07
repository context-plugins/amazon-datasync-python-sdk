from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAgentsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specifies the maximum number of DataSync agents to list in a response. By default, a response shows a maximum of
    100 agents."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specifies an opaque string that indicates the position to begin the next list of results in the response."""


class ListAgentsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
