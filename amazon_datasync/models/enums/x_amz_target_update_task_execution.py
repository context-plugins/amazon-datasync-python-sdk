from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTaskExecution(str, Enum):
    FMRS_SERVICE_UPDATE_TASK_EXECUTION = "FmrsService.UpdateTaskExecution"

    __str__ = str.__str__


XAmzTargetUpdateTaskExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTaskExecution | str, open_enum_validator(XAmzTargetUpdateTaskExecution)
]
