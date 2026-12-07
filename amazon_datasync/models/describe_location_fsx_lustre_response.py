from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DescribeLocationFsxLustreResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The Amazon Resource Name (ARN) of the FSx for Lustre location that was described."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """The URI of the FSx for Lustre location that was described."""

    security_group_arns: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupArns")
    """The Amazon Resource Names (ARNs) of the security groups that are configured for the FSx for Lustre file
    system."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that the FSx for Lustre location was created."""


class DescribeLocationFsxLustreResponseDict(TypedDict):
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
    security_group_arns: NotRequired[list[str]]
    creation_time: NotRequired[RFC3339DateTime]
