from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLocationFsxLustre(str, Enum):
    FMRS_SERVICE_UPDATE_LOCATION_FSX_LUSTRE = "FmrsService.UpdateLocationFsxLustre"

    __str__ = str.__str__


XAmzTargetUpdateLocationFsxLustreOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLocationFsxLustre | str, open_enum_validator(XAmzTargetUpdateLocationFsxLustre)
]
