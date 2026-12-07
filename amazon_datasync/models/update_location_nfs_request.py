from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .nfs_mount_options import NfsMountOptions, NfsMountOptionsDict
from .on_prem_config import OnPremConfig, OnPremConfigDict


class UpdateLocationNfsRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the Amazon Resource Name (ARN) of the NFS transfer location that you want to update."""

    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies the export path in your NFS file server that you want DataSync to mount. This path (or a subdirectory
    of the path) is where DataSync transfers data to or from. For information on configuring an export for DataSync, see
    Accessing NFS file servers."""

    server_hostname: Optional[str] = Field(default=UNSET, alias="ServerHostname")
    """Specifies the DNS name or IP address (IPv4 or IPv6) of the NFS file server that your DataSync agent connects
    to."""

    on_prem_config: Optional[OnPremConfig] = Field(default=UNSET, alias="OnPremConfig")
    mount_options: Optional[NfsMountOptions] = Field(default=UNSET, alias="MountOptions")


class UpdateLocationNfsRequestDict(TypedDict):
    location_arn: str
    subdirectory: NotRequired[str]
    server_hostname: NotRequired[str]
    on_prem_config: NotRequired[OnPremConfigDict]
    mount_options: NotRequired[NfsMountOptionsDict]
