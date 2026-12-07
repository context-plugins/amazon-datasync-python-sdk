from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLocationSmb(str, Enum):
    FMRS_SERVICE_DESCRIBE_LOCATION_SMB = "FmrsService.DescribeLocationSmb"

    __str__ = str.__str__


XAmzTargetDescribeLocationSmbOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLocationSmb | str, open_enum_validator(XAmzTargetDescribeLocationSmb)
]
