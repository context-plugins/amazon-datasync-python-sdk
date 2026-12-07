from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Platform(SdkBaseModel):
    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the DataSync agent."""


class PlatformDict(TypedDict):
    version: NotRequired[str]
