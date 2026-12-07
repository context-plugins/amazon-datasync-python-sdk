from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLocationFsxWindowsResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the FSx for Windows File Server file system location you created."""


class CreateLocationFsxWindowsResponseDict(TypedDict):
    location_arn: NotRequired[str]
