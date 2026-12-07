from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_list_entry import TagListEntry, TagListEntryDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """Specifies the Amazon Resource Name (ARN) of the resource to apply the tag to."""

    tags: list[TagListEntry] = Field(alias="Tags")
    """Specifies the tags that you want to apply to the resource."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagListEntryDict]
