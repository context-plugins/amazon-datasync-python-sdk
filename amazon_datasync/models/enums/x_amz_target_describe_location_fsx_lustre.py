from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLocationFsxLustre(str, Enum):
    FMRS_SERVICE_DESCRIBE_LOCATION_FSX_LUSTRE = "FmrsService.DescribeLocationFsxLustre"

    __str__ = str.__str__


XAmzTargetDescribeLocationFsxLustreOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLocationFsxLustre | str, open_enum_validator(XAmzTargetDescribeLocationFsxLustre)
]
