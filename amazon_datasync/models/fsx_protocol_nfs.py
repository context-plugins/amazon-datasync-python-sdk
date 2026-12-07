from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .nfs_mount_options import NfsMountOptions, NfsMountOptionsDict


class FsxProtocolNfs(SdkBaseModel):
    mount_options: Optional[NfsMountOptions] = Field(default=UNSET, alias="MountOptions")


class FsxProtocolNfsDict(TypedDict):
    mount_options: NotRequired[NfsMountOptionsDict]
