from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLocationFsxOntapResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """Specifies the ARN of the FSx for ONTAP file system location that you create."""


class CreateLocationFsxOntapResponseDict(TypedDict):
    location_arn: NotRequired[str]
