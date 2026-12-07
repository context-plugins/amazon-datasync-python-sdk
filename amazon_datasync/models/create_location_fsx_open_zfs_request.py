from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fsx_protocol import FsxProtocol, FsxProtocolDict
from .tag_list_entry import TagListEntry, TagListEntryDict


class CreateLocationFsxOpenZfsRequest(SdkBaseModel):
    fsx_filesystem_arn: str = Field(alias="FsxFilesystemArn")
    """The Amazon Resource Name (ARN) of the FSx for OpenZFS file system."""

    protocol: FsxProtocol = Field(alias="Protocol")
    security_group_arns: list[str] = Field(alias="SecurityGroupArns")
    """The ARNs of the security groups that are used to configure the FSx for OpenZFS file system."""

    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """A subdirectory in the location's path that must begin with /fsx. DataSync uses this subdirectory to read or write
    data (depending on whether the file system is a source or destination location)."""

    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """The key-value pair that represents a tag that you want to add to the resource. The value can be an empty string.
    This value helps you manage, filter, and search for your resources. We recommend that you create a name tag for your
    location."""


class CreateLocationFsxOpenZfsRequestDict(TypedDict):
    fsx_filesystem_arn: str
    protocol: FsxProtocolDict
    security_group_arns: list[str]
    subdirectory: NotRequired[str]
    tags: NotRequired[list[TagListEntryDict]]
