from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict
from .enums.authentication_type_describe_location_smb_response import AuthenticationTypeDescribeLocationSmbResponseOrStr
from .managed_secret_config import ManagedSecretConfig, ManagedSecretConfigDict
from .smb_mount_options import SmbMountOptions, SmbMountOptionsDict


class DescribeLocationSmbResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the SMB location."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """The URI of the SMB location."""

    agent_arns: Optional[list[str]] = Field(default=UNSET, alias="AgentArns")
    """The ARNs of the DataSync agents that can connect with your SMB file server."""

    user: Optional[str] = Field(default=UNSET, alias="User")
    """The user that can mount and access the files, folders, and file metadata in your SMB file server. This element
    applies only if AuthenticationType is set to NTLM."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The name of the Windows domain that the SMB file server belongs to. This element applies only if
    AuthenticationType is set to NTLM."""

    mount_options: Optional[SmbMountOptions] = Field(default=UNSET, alias="MountOptions")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that the SMB location was created."""

    dns_ip_addresses: Optional[list[str]] = Field(default=UNSET, alias="DnsIpAddresses")
    """The IPv4 or IPv6 addresses for the DNS servers that your SMB file server belongs to. This element applies only if
    AuthenticationType is set to KERBEROS."""

    kerberos_principal: Optional[str] = Field(default=UNSET, alias="KerberosPrincipal")
    """The Kerberos principal that has permission to access the files, folders, and file metadata in your SMB file
    server."""

    authentication_type: Optional[AuthenticationTypeDescribeLocationSmbResponseOrStr] = Field(
        default=UNSET, alias="AuthenticationType"
    )
    """The authentication protocol that DataSync uses to connect to your SMB file server."""

    managed_secret_config: Optional[ManagedSecretConfig] = Field(default=UNSET, alias="ManagedSecretConfig")
    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")


class DescribeLocationSmbResponseDict(TypedDict):
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
    agent_arns: NotRequired[list[str]]
    user: NotRequired[str]
    domain: NotRequired[str]
    mount_options: NotRequired[SmbMountOptionsDict]
    creation_time: NotRequired[RFC3339DateTime]
    dns_ip_addresses: NotRequired[list[str]]
    kerberos_principal: NotRequired[str]
    authentication_type: NotRequired[AuthenticationTypeDescribeLocationSmbResponseOrStr]
    managed_secret_config: NotRequired[ManagedSecretConfigDict]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
