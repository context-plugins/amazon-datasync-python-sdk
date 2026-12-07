from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeLocationAzureBlobRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the Amazon Resource Name (ARN) of your Azure Blob Storage transfer location."""


class DescribeLocationAzureBlobRequestDict(TypedDict):
    location_arn: str
