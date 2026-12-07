from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLocationObjectStorage(str, Enum):
    FMRS_SERVICE_DESCRIBE_LOCATION_OBJECT_STORAGE = "FmrsService.DescribeLocationObjectStorage"

    __str__ = str.__str__


XAmzTargetDescribeLocationObjectStorageOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLocationObjectStorage | str, open_enum_validator(XAmzTargetDescribeLocationObjectStorage)
]
