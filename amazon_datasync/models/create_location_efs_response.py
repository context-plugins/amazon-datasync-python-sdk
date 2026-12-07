from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLocationEfsResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The Amazon Resource Name (ARN) of the Amazon EFS file system location that you create."""


class CreateLocationEfsResponseDict(TypedDict):
    location_arn: NotRequired[str]
