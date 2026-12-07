from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLocationFsxWindows(str, Enum):
    FMRS_SERVICE_DESCRIBE_LOCATION_FSX_WINDOWS = "FmrsService.DescribeLocationFsxWindows"

    __str__ = str.__str__


XAmzTargetDescribeLocationFsxWindowsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLocationFsxWindows | str, open_enum_validator(XAmzTargetDescribeLocationFsxWindows)
]
