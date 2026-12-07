from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLocationNfsResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the transfer location that you created for your NFS file server."""


class CreateLocationNfsResponseDict(TypedDict):
    location_arn: NotRequired[str]
