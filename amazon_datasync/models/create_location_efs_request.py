from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_config import Ec2Config, Ec2ConfigDict
from .enums.in_transit_encryption import InTransitEncryptionOrStr
from .tag_list_entry import TagListEntry, TagListEntryDict


class CreateLocationEfsRequest(SdkBaseModel):
    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a mount path for your Amazon EFS file system. This is where DataSync reads or writes data on your file
    system (depending on if this is a source or destination location). By default, DataSync uses the root directory (or
    access point if you provide one by using AccessPointArn). You can also include subdirectories using forward slashes
    (for example, /path/to/folder)."""

    efs_filesystem_arn: str = Field(alias="EfsFilesystemArn")
    """Specifies the ARN for your Amazon EFS file system."""

    ec2_config: Ec2Config = Field(alias="Ec2Config")
    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """Specifies the key-value pair that represents a tag that you want to add to the resource. The value can be an
    empty string. This value helps you manage, filter, and search for your resources. We recommend that you create a
    name tag for your location."""

    access_point_arn: Optional[str] = Field(default=UNSET, alias="AccessPointArn")
    """Specifies the Amazon Resource Name (ARN) of the access point that DataSync uses to mount your Amazon EFS file
    system. For more information, see Accessing restricted file systems."""

    file_system_access_role_arn: Optional[str] = Field(default=UNSET, alias="FileSystemAccessRoleArn")
    """Specifies an Identity and Access Management (IAM) role that allows DataSync to access your Amazon EFS file
    system. For information on creating this role, see Creating a DataSync IAM role for file system access."""

    in_transit_encryption: Optional[InTransitEncryptionOrStr] = Field(default=UNSET, alias="InTransitEncryption")
    """Specifies whether you want DataSync to use Transport Layer Security (TLS) 1.2 encryption when it transfers data
    to or from your Amazon EFS file system. If you specify an access point using AccessPointArn or an IAM role using
    FileSystemAccessRoleArn, you must set this parameter to TLS1_2."""


class CreateLocationEfsRequestDict(TypedDict):
    subdirectory: NotRequired[str]
    efs_filesystem_arn: str
    ec2_config: Ec2ConfigDict
    tags: NotRequired[list[TagListEntryDict]]
    access_point_arn: NotRequired[str]
    file_system_access_role_arn: NotRequired[str]
    in_transit_encryption: NotRequired[InTransitEncryptionOrStr]
