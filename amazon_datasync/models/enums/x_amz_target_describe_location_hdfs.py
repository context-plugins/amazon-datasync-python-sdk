from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLocationHdfs(str, Enum):
    FMRS_SERVICE_DESCRIBE_LOCATION_HDFS = "FmrsService.DescribeLocationHdfs"

    __str__ = str.__str__


XAmzTargetDescribeLocationHdfsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLocationHdfs | str, open_enum_validator(XAmzTargetDescribeLocationHdfs)
]
