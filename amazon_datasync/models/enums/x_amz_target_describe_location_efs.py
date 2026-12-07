from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLocationEfs(str, Enum):
    FMRS_SERVICE_DESCRIBE_LOCATION_EFS = "FmrsService.DescribeLocationEfs"

    __str__ = str.__str__


XAmzTargetDescribeLocationEfsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLocationEfs | str, open_enum_validator(XAmzTargetDescribeLocationEfs)
]
