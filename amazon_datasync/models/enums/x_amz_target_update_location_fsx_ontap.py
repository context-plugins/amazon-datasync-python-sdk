from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLocationFsxOntap(str, Enum):
    FMRS_SERVICE_UPDATE_LOCATION_FSX_ONTAP = "FmrsService.UpdateLocationFsxOntap"

    __str__ = str.__str__


XAmzTargetUpdateLocationFsxOntapOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLocationFsxOntap | str, open_enum_validator(XAmzTargetUpdateLocationFsxOntap)
]
