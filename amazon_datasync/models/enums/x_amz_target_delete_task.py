from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteTask(str, Enum):
    FMRS_SERVICE_DELETE_TASK = "FmrsService.DeleteTask"

    __str__ = str.__str__


XAmzTargetDeleteTaskOrStr: TypeAlias = Annotated[XAmzTargetDeleteTask | str, open_enum_validator(XAmzTargetDeleteTask)]
