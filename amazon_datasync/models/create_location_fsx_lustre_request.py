from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_list_entry import TagListEntry, TagListEntryDict


class CreateLocationFsxLustreRequest(SdkBaseModel):
    fsx_filesystem_arn: str = Field(alias="FsxFilesystemArn")
    """Specifies the Amazon Resource Name (ARN) of the FSx for Lustre file system."""

    security_group_arns: list[str] = Field(alias="SecurityGroupArns")
    """Specifies the Amazon Resource Names (ARNs) of up to five security groups that provide access to your FSx for
    Lustre file system. The security groups must be able to access the file system's ports. The file system must also
    allow access from the security groups. For information about file system access, see the Amazon FSx for Lustre User
    Guide ."""

    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a mount path for your FSx for Lustre file system. The path can include subdirectories. When the
    location is used as a source, DataSync reads data from the mount path. When the location is used as a destination,
    DataSync writes data to the mount path. If you don't include this parameter, DataSync uses the file system's root
    directory (/)."""

    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We
    recommend creating at least a name tag for your location."""


class CreateLocationFsxLustreRequestDict(TypedDict):
    fsx_filesystem_arn: str
    security_group_arns: list[str]
    subdirectory: NotRequired[str]
    tags: NotRequired[list[TagListEntryDict]]
