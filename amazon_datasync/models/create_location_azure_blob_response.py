from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLocationAzureBlobResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the Azure Blob Storage transfer location that you created."""


class CreateLocationAzureBlobResponseDict(TypedDict):
    location_arn: NotRequired[str]
