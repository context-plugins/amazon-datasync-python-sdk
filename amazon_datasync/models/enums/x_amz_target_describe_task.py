from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTask(str, Enum):
    FMRS_SERVICE_DESCRIBE_TASK = "FmrsService.DescribeTask"

    __str__ = str.__str__


XAmzTargetDescribeTaskOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTask | str, open_enum_validator(XAmzTargetDescribeTask)
]
