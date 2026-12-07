from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeLocationObjectStorageRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the Amazon Resource Name (ARN) of the object storage system location."""


class DescribeLocationObjectStorageRequestDict(TypedDict):
    location_arn: str
