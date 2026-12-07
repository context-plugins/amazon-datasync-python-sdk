from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateLocationFsxLustreRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the Amazon Resource Name (ARN) of the FSx for Lustre transfer location that you're updating."""

    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a mount path for your FSx for Lustre file system. The path can include subdirectories. When the
    location is used as a source, DataSync reads data from the mount path. When the location is used as a destination,
    DataSync writes data to the mount path. If you don't include this parameter, DataSync uses the file system's root
    directory (/)."""


class UpdateLocationFsxLustreRequestDict(TypedDict):
    location_arn: str
    subdirectory: NotRequired[str]
