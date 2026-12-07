from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLocationEfs(str, Enum):
    FMRS_SERVICE_UPDATE_LOCATION_EFS = "FmrsService.UpdateLocationEfs"

    __str__ = str.__str__


XAmzTargetUpdateLocationEfsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLocationEfs | str, open_enum_validator(XAmzTargetUpdateLocationEfs)
]
