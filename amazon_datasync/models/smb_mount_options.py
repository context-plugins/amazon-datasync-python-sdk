from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.version_smb_mount_options import VersionSmbMountOptionsOrStr


class SmbMountOptions(SdkBaseModel):
    version: Optional[VersionSmbMountOptionsOrStr] = Field(default=UNSET, alias="Version")
    """By default, DataSync automatically chooses an SMB protocol version based on negotiation with your SMB file
    server. You also can configure DataSync to use a specific SMB version, but we recommend doing this only if DataSync
    has trouble negotiating with the SMB file server automatically. These are the following options for configuring the
    SMB version: AUTOMATIC (default): DataSync and the SMB file server negotiate the highest version of SMB that they
    mutually support between 2.1 and 3.1.1. This is the recommended option. If you instead choose a specific version
    that your file server doesn't supp"""


class SmbMountOptionsDict(TypedDict):
    version: NotRequired[VersionSmbMountOptionsOrStr]
