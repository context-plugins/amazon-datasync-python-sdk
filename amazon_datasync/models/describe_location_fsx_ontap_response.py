from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .fsx_protocol import FsxProtocol, FsxProtocolDict


class DescribeLocationFsxOntapResponse(SdkBaseModel):
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that the location was created."""

    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the FSx for ONTAP file system location."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """The uniform resource identifier (URI) of the FSx for ONTAP file system location."""

    protocol: Optional[FsxProtocol] = Field(default=UNSET, alias="Protocol")
    security_group_arns: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupArns")
    """The security groups that DataSync uses to access your FSx for ONTAP file system."""

    storage_virtual_machine_arn: Optional[str] = Field(default=UNSET, alias="StorageVirtualMachineArn")
    """The ARN of the storage virtual machine (SVM) on your FSx for ONTAP file system where you're copying data to or
    from."""

    fsx_filesystem_arn: Optional[str] = Field(default=UNSET, alias="FsxFilesystemArn")
    """The ARN of the FSx for ONTAP file system."""


class DescribeLocationFsxOntapResponseDict(TypedDict):
    creation_time: NotRequired[RFC3339DateTime]
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
    protocol: NotRequired[FsxProtocolDict]
    security_group_arns: NotRequired[list[str]]
    storage_virtual_machine_arn: NotRequired[str]
    fsx_filesystem_arn: NotRequired[str]
