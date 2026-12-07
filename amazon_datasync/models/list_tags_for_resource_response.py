from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_list_entry import TagListEntry, TagListEntryDict


class ListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """An array of tags applied to the specified resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The opaque string that indicates the position to begin the next list of results in the response."""


class ListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[TagListEntryDict]]
    next_token: NotRequired[str]
