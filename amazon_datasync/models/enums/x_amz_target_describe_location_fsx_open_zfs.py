from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLocationFsxOpenZfs(str, Enum):
    FMRS_SERVICE_DESCRIBE_LOCATION_FSX_OPEN_ZFS = "FmrsService.DescribeLocationFsxOpenZfs"

    __str__ = str.__str__


XAmzTargetDescribeLocationFsxOpenZfsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLocationFsxOpenZfs | str, open_enum_validator(XAmzTargetDescribeLocationFsxOpenZfs)
]
