from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.version import VersionOrStr


class NfsMountOptions(SdkBaseModel):
    version: Optional[VersionOrStr] = Field(default=UNSET, alias="Version")
    """Specifies the NFS version that you want DataSync to use when mounting your NFS share. If the server refuses to
    use the version specified, the task fails. You can specify the following options: AUTOMATIC (default): DataSync
    chooses NFS version 4.1. For Amazon FSx for OpenZFS locations, DataSync first attempts to use NFS version 4.2, then
    falls back to version 4.1, and then to earlier versions if needed. NFS3: Stateless protocol version that allows for
    asynchronous writes on the server. NFSv4_0: Stateful, firewall-friendly protocol version that supports delegations
    and pseudo file systems. NFSv4"""


class NfsMountOptionsDict(TypedDict):
    version: NotRequired[VersionOrStr]
