from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeTaskResponse(str, Enum):
    """The status of your task. For information about what each status means, see Task statuses."""

    AVAILABLE = "AVAILABLE"
    CREATING = "CREATING"
    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    UNAVAILABLE = "UNAVAILABLE"

    __str__ = str.__str__


StatusDescribeTaskResponseOrStr: TypeAlias = Annotated[
    StatusDescribeTaskResponse | str, open_enum_validator(StatusDescribeTaskResponse)
]
