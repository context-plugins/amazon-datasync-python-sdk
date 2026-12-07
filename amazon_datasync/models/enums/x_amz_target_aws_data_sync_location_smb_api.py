from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncLocationSmbApi(str, Enum):
    FMRS_SERVICE_CREATE_LOCATION_SMB = "FmrsService.CreateLocationSmb"

    __str__ = str.__str__


XAmzTargetAwsDataSyncLocationSmbApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncLocationSmbApi | str, open_enum_validator(XAmzTargetAwsDataSyncLocationSmbApi)
]
