from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .fsx_protocol import FsxProtocol, FsxProtocolDict


class DescribeLocationFsxOpenZfsResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the FSx for OpenZFS location that was described."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """The uniform resource identifier (URI) of the FSx for OpenZFS location that was described. Example:
    fsxz://us-west-2.fs-1234567890abcdef02/fsx/folderA/folder"""

    security_group_arns: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupArns")
    """The ARNs of the security groups that are configured for the FSx for OpenZFS file system."""

    protocol: Optional[FsxProtocol] = Field(default=UNSET, alias="Protocol")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that the FSx for OpenZFS location was created."""


class DescribeLocationFsxOpenZfsResponseDict(TypedDict):
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
    security_group_arns: NotRequired[list[str]]
    protocol: NotRequired[FsxProtocolDict]
    creation_time: NotRequired[RFC3339DateTime]
