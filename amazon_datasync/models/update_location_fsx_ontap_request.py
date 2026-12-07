from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fsx_update_protocol import FsxUpdateProtocol, FsxUpdateProtocolDict


class UpdateLocationFsxOntapRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the Amazon Resource Name (ARN) of the FSx for ONTAP transfer location that you're updating."""

    protocol: Optional[FsxUpdateProtocol] = Field(default=UNSET, alias="Protocol")
    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a path to the file share in the storage virtual machine (SVM) where you want to transfer data to or
    from. You can specify a junction path (also known as a mount point), qtree path (for NFS file shares), or share name
    (for SMB file shares). For example, your mount path might be /vol1, /vol1/tree1, or /share1. Don't specify a
    junction path in the SVM's root volume. For more information, see Managing FSx for ONTAP storage virtual machines in
    the Amazon FSx for NetApp ONTAP User Guide."""


class UpdateLocationFsxOntapRequestDict(TypedDict):
    location_arn: str
    protocol: NotRequired[FsxUpdateProtocolDict]
    subdirectory: NotRequired[str]
