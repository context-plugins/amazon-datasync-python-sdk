from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagListEntry(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key for an Amazon Web Services resource tag."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value for an Amazon Web Services resource tag."""


class TagListEntryDict(TypedDict):
    key: str
    value: NotRequired[str]
