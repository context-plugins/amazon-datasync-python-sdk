from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTaskExecutionListEntry(str, Enum):
    """The status of a task execution. For more information, see Task execution statuses."""

    QUEUED = "QUEUED"
    CANCELLING = "CANCELLING"
    LAUNCHING = "LAUNCHING"
    PREPARING = "PREPARING"
    TRANSFERRING = "TRANSFERRING"
    VERIFYING = "VERIFYING"
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusTaskExecutionListEntryOrStr: TypeAlias = Annotated[
    StatusTaskExecutionListEntry | str, open_enum_validator(StatusTaskExecutionListEntry)
]
