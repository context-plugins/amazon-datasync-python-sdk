from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeLocationFsxOntapRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the Amazon Resource Name (ARN) of the FSx for ONTAP file system location that you want information
    about."""


class DescribeLocationFsxOntapRequestDict(TypedDict):
    location_arn: str
