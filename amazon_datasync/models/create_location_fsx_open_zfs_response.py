from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLocationFsxOpenZfsResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the FSx for OpenZFS file system location that you created."""


class CreateLocationFsxOpenZfsResponseDict(TypedDict):
    location_arn: NotRequired[str]
