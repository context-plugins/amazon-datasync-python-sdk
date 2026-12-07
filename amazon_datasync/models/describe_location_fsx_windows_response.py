from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict
from .managed_secret_config import ManagedSecretConfig, ManagedSecretConfigDict


class DescribeLocationFsxWindowsResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the FSx for Windows File Server location."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """The uniform resource identifier (URI) of the FSx for Windows File Server location."""

    security_group_arns: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupArns")
    """The ARNs of the Amazon EC2 security groups that provide access to your file system's preferred subnet. For
    information about configuring security groups for file system access, see the Amazon FSx for Windows File Server
    User Guide ."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that the FSx for Windows File Server location was created."""

    user: Optional[str] = Field(default=UNSET, alias="User")
    """The user with the permissions to mount and access the FSx for Windows File Server file system."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The name of the Microsoft Active Directory domain that the FSx for Windows File Server file system belongs to."""

    managed_secret_config: Optional[ManagedSecretConfig] = Field(default=UNSET, alias="ManagedSecretConfig")
    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")


class DescribeLocationFsxWindowsResponseDict(TypedDict):
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
    security_group_arns: NotRequired[list[str]]
    creation_time: NotRequired[RFC3339DateTime]
    user: NotRequired[str]
    domain: NotRequired[str]
    managed_secret_config: NotRequired[ManagedSecretConfigDict]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
