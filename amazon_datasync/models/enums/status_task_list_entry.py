from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTaskListEntry(str, Enum):
    """The status of the task."""

    AVAILABLE = "AVAILABLE"
    CREATING = "CREATING"
    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    UNAVAILABLE = "UNAVAILABLE"

    __str__ = str.__str__


StatusTaskListEntryOrStr: TypeAlias = Annotated[StatusTaskListEntry | str, open_enum_validator(StatusTaskListEntry)]
