from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLocationSmbResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the SMB location that you created."""


class CreateLocationSmbResponseDict(TypedDict):
    location_arn: NotRequired[str]
