from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLocationFsxOntap(str, Enum):
    FMRS_SERVICE_DESCRIBE_LOCATION_FSX_ONTAP = "FmrsService.DescribeLocationFsxOntap"

    __str__ = str.__str__


XAmzTargetDescribeLocationFsxOntapOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLocationFsxOntap | str, open_enum_validator(XAmzTargetDescribeLocationFsxOntap)
]
