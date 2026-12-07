from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fsx_protocol import FsxProtocol, FsxProtocolDict


class UpdateLocationFsxOpenZfsRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the Amazon Resource Name (ARN) of the FSx for OpenZFS transfer location that you're updating."""

    protocol: Optional[FsxProtocol] = Field(default=UNSET, alias="Protocol")
    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a subdirectory in the location's path that must begin with /fsx. DataSync uses this subdirectory to
    read or write data (depending on whether the file system is a source or destination location)."""


class UpdateLocationFsxOpenZfsRequestDict(TypedDict):
    location_arn: str
    protocol: NotRequired[FsxProtocolDict]
    subdirectory: NotRequired[str]
