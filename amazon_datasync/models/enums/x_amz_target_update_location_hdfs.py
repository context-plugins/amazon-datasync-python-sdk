from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLocationHdfs(str, Enum):
    FMRS_SERVICE_UPDATE_LOCATION_HDFS = "FmrsService.UpdateLocationHdfs"

    __str__ = str.__str__


XAmzTargetUpdateLocationHdfsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLocationHdfs | str, open_enum_validator(XAmzTargetUpdateLocationHdfs)
]
