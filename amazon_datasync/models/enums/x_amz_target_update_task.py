from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTask(str, Enum):
    FMRS_SERVICE_UPDATE_TASK = "FmrsService.UpdateTask"

    __str__ = str.__str__


XAmzTargetUpdateTaskOrStr: TypeAlias = Annotated[XAmzTargetUpdateTask | str, open_enum_validator(XAmzTargetUpdateTask)]
