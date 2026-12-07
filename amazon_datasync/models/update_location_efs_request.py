from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.in_transit_encryption import InTransitEncryptionOrStr


class UpdateLocationEfsRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the Amazon Resource Name (ARN) of the Amazon EFS transfer location that you're updating."""

    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a mount path for your Amazon EFS file system. This is where DataSync reads or writes data on your file
    system (depending on if this is a source or destination location). By default, DataSync uses the root directory (or
    access point if you provide one by using AccessPointArn). You can also include subdirectories using forward slashes
    (for example, /path/to/folder)."""

    access_point_arn: Optional[str] = Field(default=UNSET, alias="AccessPointArn")
    """Specifies the Amazon Resource Name (ARN) of the access point that DataSync uses to mount your Amazon EFS file
    system. For more information, see Accessing restricted Amazon EFS file systems."""

    file_system_access_role_arn: Optional[str] = Field(default=UNSET, alias="FileSystemAccessRoleArn")
    """Specifies an Identity and Access Management (IAM) role that allows DataSync to access your Amazon EFS file
    system. For information on creating this role, see Creating a DataSync IAM role for Amazon EFS file system
    access."""

    in_transit_encryption: Optional[InTransitEncryptionOrStr] = Field(default=UNSET, alias="InTransitEncryption")
    """Specifies whether you want DataSync to use Transport Layer Security (TLS) 1.2 encryption when it transfers data
    to or from your Amazon EFS file system. If you specify an access point using AccessPointArn or an IAM role using
    FileSystemAccessRoleArn, you must set this parameter to TLS1_2."""


class UpdateLocationEfsRequestDict(TypedDict):
    location_arn: str
    subdirectory: NotRequired[str]
    access_point_arn: NotRequired[str]
    file_system_access_role_arn: NotRequired[str]
    in_transit_encryption: NotRequired[InTransitEncryptionOrStr]
