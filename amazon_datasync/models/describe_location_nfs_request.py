from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeLocationNfsRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the Amazon Resource Name (ARN) of the NFS location that you want information about."""


class DescribeLocationNfsRequestDict(TypedDict):
    location_arn: str
