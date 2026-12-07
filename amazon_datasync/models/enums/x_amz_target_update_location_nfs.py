from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLocationNfs(str, Enum):
    FMRS_SERVICE_UPDATE_LOCATION_NFS = "FmrsService.UpdateLocationNfs"

    __str__ = str.__str__


XAmzTargetUpdateLocationNfsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLocationNfs | str, open_enum_validator(XAmzTargetUpdateLocationNfs)
]
