from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeLocationEfsRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """The Amazon Resource Name (ARN) of the Amazon EFS file system location that you want information about."""


class DescribeLocationEfsRequestDict(TypedDict):
    location_arn: str
