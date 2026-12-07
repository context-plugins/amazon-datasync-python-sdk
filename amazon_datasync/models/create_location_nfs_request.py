from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .nfs_mount_options import NfsMountOptions, NfsMountOptionsDict
from .on_prem_config import OnPremConfig, OnPremConfigDict
from .tag_list_entry import TagListEntry, TagListEntryDict


class CreateLocationNfsRequest(SdkBaseModel):
    subdirectory: str = Field(alias="Subdirectory")
    """Specifies the export path in your NFS file server that you want DataSync to mount. This path (or a subdirectory
    of the path) is where DataSync transfers data to or from. For information on configuring an export for DataSync, see
    Accessing NFS file servers."""

    server_hostname: str = Field(alias="ServerHostname")
    """Specifies the DNS name or IP address (IPv4 or IPv6) of the NFS file server that your DataSync agent connects
    to."""

    on_prem_config: OnPremConfig = Field(alias="OnPremConfig")
    mount_options: Optional[NfsMountOptions] = Field(default=UNSET, alias="MountOptions")
    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We
    recommend creating at least a name tag for your location."""


class CreateLocationNfsRequestDict(TypedDict):
    subdirectory: str
    server_hostname: str
    on_prem_config: OnPremConfigDict
    mount_options: NotRequired[NfsMountOptionsDict]
    tags: NotRequired[list[TagListEntryDict]]
