from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncTaskExecutionApi(str, Enum):
    FMRS_SERVICE_CANCEL_TASK_EXECUTION = "FmrsService.CancelTaskExecution"

    __str__ = str.__str__


XAmzTargetAwsDataSyncTaskExecutionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncTaskExecutionApi | str, open_enum_validator(XAmzTargetAwsDataSyncTaskExecutionApi)
]
