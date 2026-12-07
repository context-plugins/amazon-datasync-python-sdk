from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLocationObjectStorage(str, Enum):
    FMRS_SERVICE_UPDATE_LOCATION_OBJECT_STORAGE = "FmrsService.UpdateLocationObjectStorage"

    __str__ = str.__str__


XAmzTargetUpdateLocationObjectStorageOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLocationObjectStorage | str, open_enum_validator(XAmzTargetUpdateLocationObjectStorage)
]
