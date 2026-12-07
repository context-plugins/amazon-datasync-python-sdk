from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLocationObjectStorageResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """Specifies the ARN of the object storage system location that you create."""


class CreateLocationObjectStorageResponseDict(TypedDict):
    location_arn: NotRequired[str]
