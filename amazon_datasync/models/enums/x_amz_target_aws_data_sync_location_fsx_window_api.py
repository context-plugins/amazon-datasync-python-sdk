from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncLocationFsxWindowApi(str, Enum):
    FMRS_SERVICE_CREATE_LOCATION_FSX_WINDOWS = "FmrsService.CreateLocationFsxWindows"

    __str__ = str.__str__


XAmzTargetAwsDataSyncLocationFsxWindowApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncLocationFsxWindowApi | str, open_enum_validator(XAmzTargetAwsDataSyncLocationFsxWindowApi)
]
