from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncLocationFsxLustreApi(str, Enum):
    FMRS_SERVICE_CREATE_LOCATION_FSX_LUSTRE = "FmrsService.CreateLocationFsxLustre"

    __str__ = str.__str__


XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncLocationFsxLustreApi | str, open_enum_validator(XAmzTargetAwsDataSyncLocationFsxLustreApi)
]
