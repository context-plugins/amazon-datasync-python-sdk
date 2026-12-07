from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeLocationFsxLustreRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """The Amazon Resource Name (ARN) of the FSx for Lustre location to describe."""


class DescribeLocationFsxLustreRequestDict(TypedDict):
    location_arn: str
