from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTasks(str, Enum):
    FMRS_SERVICE_LIST_TASKS = "FmrsService.ListTasks"

    __str__ = str.__str__


XAmzTargetListTasksOrStr: TypeAlias = Annotated[XAmzTargetListTasks | str, open_enum_validator(XAmzTargetListTasks)]
