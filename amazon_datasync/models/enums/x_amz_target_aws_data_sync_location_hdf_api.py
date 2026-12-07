from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncLocationHdfApi(str, Enum):
    FMRS_SERVICE_CREATE_LOCATION_HDFS = "FmrsService.CreateLocationHdfs"

    __str__ = str.__str__


XAmzTargetAwsDataSyncLocationHdfApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncLocationHdfApi | str, open_enum_validator(XAmzTargetAwsDataSyncLocationHdfApi)
]
