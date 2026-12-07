from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLocation(str, Enum):
    FMRS_SERVICE_DELETE_LOCATION = "FmrsService.DeleteLocation"

    __str__ = str.__str__


XAmzTargetDeleteLocationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLocation | str, open_enum_validator(XAmzTargetDeleteLocation)
]
