from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLocationNfs(str, Enum):
    FMRS_SERVICE_DESCRIBE_LOCATION_NFS = "FmrsService.DescribeLocationNfs"

    __str__ = str.__str__


XAmzTargetDescribeLocationNfsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLocationNfs | str, open_enum_validator(XAmzTargetDescribeLocationNfs)
]
