from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fsx_protocol_nfs import FsxProtocolNfs, FsxProtocolNfsDict
from .fsx_protocol_smb import FsxProtocolSmb, FsxProtocolSmbDict


class FsxProtocol(SdkBaseModel):
    nfs: Optional[FsxProtocolNfs] = Field(default=UNSET, alias="NFS")
    smb: Optional[FsxProtocolSmb] = Field(default=UNSET, alias="SMB")


class FsxProtocolDict(TypedDict):
    nfs: NotRequired[FsxProtocolNfsDict]
    smb: NotRequired[FsxProtocolSmbDict]
