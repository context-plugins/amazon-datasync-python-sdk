from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeLocationFsxWindowsRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the Amazon Resource Name (ARN) of the FSx for Windows File Server location."""


class DescribeLocationFsxWindowsRequestDict(TypedDict):
    location_arn: str
