from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeLocationFsxOpenZfsRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """The Amazon Resource Name (ARN) of the FSx for OpenZFS location to describe."""


class DescribeLocationFsxOpenZfsRequestDict(TypedDict):
    location_arn: str
