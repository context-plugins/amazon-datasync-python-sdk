from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLocationFsxOpenZfs(str, Enum):
    FMRS_SERVICE_UPDATE_LOCATION_FSX_OPEN_ZFS = "FmrsService.UpdateLocationFsxOpenZfs"

    __str__ = str.__str__


XAmzTargetUpdateLocationFsxOpenZfsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLocationFsxOpenZfs | str, open_enum_validator(XAmzTargetUpdateLocationFsxOpenZfs)
]
