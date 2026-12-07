from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .nfs_mount_options import NfsMountOptions, NfsMountOptionsDict
from .on_prem_config import OnPremConfig, OnPremConfigDict


class DescribeLocationNfsResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the NFS location."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """The URI of the NFS location."""

    on_prem_config: Optional[OnPremConfig] = Field(default=UNSET, alias="OnPremConfig")
    mount_options: Optional[NfsMountOptions] = Field(default=UNSET, alias="MountOptions")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time when the NFS location was created."""


class DescribeLocationNfsResponseDict(TypedDict):
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
    on_prem_config: NotRequired[OnPremConfigDict]
    mount_options: NotRequired[NfsMountOptionsDict]
    creation_time: NotRequired[RFC3339DateTime]
