from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict


class UpdateLocationFsxWindowsRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the ARN of the FSx for Windows File Server transfer location that you're updating."""

    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a mount path for your file system using forward slashes. DataSync uses this subdirectory to read or
    write data (depending on whether the file system is a source or destination location)."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """Specifies the name of the Windows domain that your FSx for Windows File Server file system belongs to. If you
    have multiple Active Directory domains in your environment, configuring this parameter makes sure that DataSync
    connects to the right file system."""

    user: Optional[str] = Field(default=UNSET, alias="User")
    """Specifies the user with the permissions to mount and access the files, folders, and file metadata in your FSx for
    Windows File Server file system. For information about choosing a user with the right level of access for your
    transfer, see required permissions for FSx for Windows File Server locations."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """Specifies the password of the user with the permissions to mount and access the files, folders, and file metadata
    in your FSx for Windows File Server file system."""

    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")


class UpdateLocationFsxWindowsRequestDict(TypedDict):
    location_arn: str
    subdirectory: NotRequired[str]
    domain: NotRequired[str]
    user: NotRequired[str]
    password: NotRequired[str]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
