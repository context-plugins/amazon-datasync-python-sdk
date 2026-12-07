from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateTask(str, Enum):
    FMRS_SERVICE_CREATE_TASK = "FmrsService.CreateTask"

    __str__ = str.__str__


XAmzTargetCreateTaskOrStr: TypeAlias = Annotated[XAmzTargetCreateTask | str, open_enum_validator(XAmzTargetCreateTask)]
