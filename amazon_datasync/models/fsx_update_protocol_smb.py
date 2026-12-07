from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict
from .smb_mount_options import SmbMountOptions, SmbMountOptionsDict


class FsxUpdateProtocolSmb(SdkBaseModel):
    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """Specifies the name of the Windows domain that your storage virtual machine (SVM) belongs to. If you have multiple
    Active Directory domains in your environment, configuring this parameter makes sure that DataSync connects to the
    right SVM."""

    mount_options: Optional[SmbMountOptions] = Field(default=UNSET, alias="MountOptions")
    password: Optional[str] = Field(default=UNSET, alias="Password")
    """Specifies the password of a user who has permission to access your SVM."""

    user: Optional[str] = Field(default=UNSET, alias="User")
    """Specifies a user that can mount and access the files, folders, and metadata in your SVM. For information about
    choosing a user with the right level of access for your transfer, see Using the SMB protocol."""

    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")


class FsxUpdateProtocolSmbDict(TypedDict):
    domain: NotRequired[str]
    mount_options: NotRequired[SmbMountOptionsDict]
    password: NotRequired[str]
    user: NotRequired[str]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
