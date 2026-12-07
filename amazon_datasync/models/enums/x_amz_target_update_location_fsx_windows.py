from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLocationFsxWindows(str, Enum):
    FMRS_SERVICE_UPDATE_LOCATION_FSX_WINDOWS = "FmrsService.UpdateLocationFsxWindows"

    __str__ = str.__str__


XAmzTargetUpdateLocationFsxWindowsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLocationFsxWindows | str, open_enum_validator(XAmzTargetUpdateLocationFsxWindows)
]
