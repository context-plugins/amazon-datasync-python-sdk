from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict
from .tag_list_entry import TagListEntry, TagListEntryDict


class CreateLocationFsxWindowsRequest(SdkBaseModel):
    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a mount path for your file system using forward slashes. This is where DataSync reads or writes data
    (depending on if this is a source or destination location)."""

    fsx_filesystem_arn: str = Field(alias="FsxFilesystemArn")
    """Specifies the Amazon Resource Name (ARN) for the FSx for Windows File Server file system."""

    security_group_arns: list[str] = Field(alias="SecurityGroupArns")
    """Specifies the ARNs of the Amazon EC2 security groups that provide access to your file system's preferred subnet.
    The security groups that you specify must be able to communicate with your file system's security groups. For
    information about configuring security groups for file system access, see the Amazon FSx for Windows File Server
    User Guide . If you choose a security group that doesn't allow connections from within itself, do one of the
    following: Configure the security group to allow it to communicate within itself. Choose a different security group
    that can communicate with the mount tar"""

    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We
    recommend creating at least a name tag for your location."""

    user: str = Field(alias="User")
    """Specifies the user with the permissions to mount and access the files, folders, and file metadata in your FSx for
    Windows File Server file system. For information about choosing a user with the right level of access for your
    transfer, see required permissions for FSx for Windows File Server locations."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """Specifies the name of the Windows domain that the FSx for Windows File Server file system belongs to. If you have
    multiple Active Directory domains in your environment, configuring this parameter makes sure that DataSync connects
    to the right file system."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """Specifies the password of the user with the permissions to mount and access the files, folders, and file metadata
    in your FSx for Windows File Server file system."""

    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")


class CreateLocationFsxWindowsRequestDict(TypedDict):
    subdirectory: NotRequired[str]
    fsx_filesystem_arn: str
    security_group_arns: list[str]
    tags: NotRequired[list[TagListEntryDict]]
    user: str
    domain: NotRequired[str]
    password: NotRequired[str]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
