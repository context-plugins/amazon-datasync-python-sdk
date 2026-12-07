from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fsx_protocol_nfs import FsxProtocolNfs, FsxProtocolNfsDict
from .fsx_update_protocol_smb import FsxUpdateProtocolSmb, FsxUpdateProtocolSmbDict


class FsxUpdateProtocol(SdkBaseModel):
    nfs: Optional[FsxProtocolNfs] = Field(default=UNSET, alias="NFS")
    smb: Optional[FsxUpdateProtocolSmb] = Field(default=UNSET, alias="SMB")


class FsxUpdateProtocolDict(TypedDict):
    nfs: NotRequired[FsxProtocolNfsDict]
    smb: NotRequired[FsxUpdateProtocolSmbDict]
