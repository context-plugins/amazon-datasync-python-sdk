from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncAmazonDatasyncRestApiApi(str, Enum):
    FMRS_SERVICE_START_TASK_EXECUTION = "FmrsService.StartTaskExecution"

    __str__ = str.__str__


XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncAmazonDatasyncRestApiApi | str,
    open_enum_validator(XAmzTargetAwsDataSyncAmazonDatasyncRestApiApi),
]
