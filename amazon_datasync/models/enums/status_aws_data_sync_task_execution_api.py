from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsDataSyncTaskExecutionApi(str, Enum):
    """The status of the task execution."""

    QUEUED = "QUEUED"
    CANCELLING = "CANCELLING"
    LAUNCHING = "LAUNCHING"
    PREPARING = "PREPARING"
    TRANSFERRING = "TRANSFERRING"
    VERIFYING = "VERIFYING"
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusAwsDataSyncTaskExecutionApiOrStr: TypeAlias = Annotated[
    StatusAwsDataSyncTaskExecutionApi | str, open_enum_validator(StatusAwsDataSyncTaskExecutionApi)
]
