from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLocationSmb(str, Enum):
    FMRS_SERVICE_UPDATE_LOCATION_SMB = "FmrsService.UpdateLocationSmb"

    __str__ = str.__str__


XAmzTargetUpdateLocationSmbOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLocationSmb | str, open_enum_validator(XAmzTargetUpdateLocationSmb)
]
