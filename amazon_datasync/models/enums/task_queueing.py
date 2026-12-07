from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskQueueing(str, Enum):
    """Specifies whether your transfer tasks should be put into a queue during certain scenarios when running multiple
    tasks. This is ENABLED by default."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


TaskQueueingOrStr: TypeAlias = Annotated[TaskQueueing | str, open_enum_validator(TaskQueueing)]
