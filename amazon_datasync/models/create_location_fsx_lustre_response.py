from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLocationFsxLustreResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The Amazon Resource Name (ARN) of the FSx for Lustre file system location that you created."""


class CreateLocationFsxLustreResponseDict(TypedDict):
    location_arn: NotRequired[str]
