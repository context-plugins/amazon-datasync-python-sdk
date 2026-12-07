from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLocationHdfsResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the source HDFS cluster location that you create."""


class CreateLocationHdfsResponseDict(TypedDict):
    location_arn: NotRequired[str]
