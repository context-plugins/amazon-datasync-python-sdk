from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fsx_protocol import FsxProtocol, FsxProtocolDict
from .tag_list_entry import TagListEntry, TagListEntryDict


class CreateLocationFsxOntapRequest(SdkBaseModel):
    protocol: FsxProtocol = Field(alias="Protocol")
    security_group_arns: list[str] = Field(alias="SecurityGroupArns")
    """Specifies the Amazon EC2 security groups that provide access to your file system's preferred subnet. The security
    groups must allow outbound traffic on the following ports (depending on the protocol you use): Network File System
    (NFS): TCP ports 111, 635, and 2049 Server Message Block (SMB): TCP port 445 Your file system's security groups must
    also allow inbound traffic on the same ports."""

    storage_virtual_machine_arn: str = Field(alias="StorageVirtualMachineArn")
    """Specifies the ARN of the storage virtual machine (SVM) in your file system where you want to copy data to or
    from."""

    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a path to the file share in the SVM where you want to transfer data to or from. You can specify a
    junction path (also known as a mount point), qtree path (for NFS file shares), or share name (for SMB file shares).
    For example, your mount path might be /vol1, /vol1/tree1, or /share1. Don't specify a junction path in the SVM's
    root volume. For more information, see Managing FSx for ONTAP storage virtual machines in the Amazon FSx for NetApp
    ONTAP User Guide."""

    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We
    recommend creating at least a name tag for your location."""


class CreateLocationFsxOntapRequestDict(TypedDict):
    protocol: FsxProtocolDict
    security_group_arns: list[str]
    storage_virtual_machine_arn: str
    subdirectory: NotRequired[str]
    tags: NotRequired[list[TagListEntryDict]]
