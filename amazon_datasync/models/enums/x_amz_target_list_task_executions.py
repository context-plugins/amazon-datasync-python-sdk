from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTaskExecutions(str, Enum):
    FMRS_SERVICE_LIST_TASK_EXECUTIONS = "FmrsService.ListTaskExecutions"

    __str__ = str.__str__


XAmzTargetListTaskExecutionsOrStr: TypeAlias = Annotated[
    XAmzTargetListTaskExecutions | str, open_enum_validator(XAmzTargetListTaskExecutions)
]
