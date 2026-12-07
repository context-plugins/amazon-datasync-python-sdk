from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTaskExecution(str, Enum):
    FMRS_SERVICE_DESCRIBE_TASK_EXECUTION = "FmrsService.DescribeTaskExecution"

    __str__ = str.__str__


XAmzTargetDescribeTaskExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTaskExecution | str, open_enum_validator(XAmzTargetDescribeTaskExecution)
]
