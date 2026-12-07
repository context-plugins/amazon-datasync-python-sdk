from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .ec2_config import Ec2Config, Ec2ConfigDict
from .enums.in_transit_encryption_describe_location_efs_response import (
    InTransitEncryptionDescribeLocationEfsResponseOrStr,
)


class DescribeLocationEfsResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the Amazon EFS file system location."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """The URL of the Amazon EFS file system location."""

    ec2_config: Optional[Ec2Config] = Field(default=UNSET, alias="Ec2Config")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that the location was created."""

    access_point_arn: Optional[str] = Field(default=UNSET, alias="AccessPointArn")
    """The ARN of the access point that DataSync uses to access the Amazon EFS file system. For more information, see
    Accessing restricted file systems."""

    file_system_access_role_arn: Optional[str] = Field(default=UNSET, alias="FileSystemAccessRoleArn")
    """The Identity and Access Management (IAM) role that allows DataSync to access your Amazon EFS file system. For
    more information, see Creating a DataSync IAM role for file system access."""

    in_transit_encryption: Optional[InTransitEncryptionDescribeLocationEfsResponseOrStr] = Field(
        default=UNSET, alias="InTransitEncryption"
    )
    """Indicates whether DataSync uses Transport Layer Security (TLS) encryption when transferring data to or from the
    Amazon EFS file system."""


class DescribeLocationEfsResponseDict(TypedDict):
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
    ec2_config: NotRequired[Ec2ConfigDict]
    creation_time: NotRequired[RFC3339DateTime]
    access_point_arn: NotRequired[str]
    file_system_access_role_arn: NotRequired[str]
    in_transit_encryption: NotRequired[InTransitEncryptionDescribeLocationEfsResponseOrStr]
