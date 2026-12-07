from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartTaskExecution(str, Enum):
    FMRS_SERVICE_START_TASK_EXECUTION = "FmrsService.StartTaskExecution"

    __str__ = str.__str__


XAmzTargetStartTaskExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetStartTaskExecution | str, open_enum_validator(XAmzTargetStartTaskExecution)
]
