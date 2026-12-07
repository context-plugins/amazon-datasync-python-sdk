from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncLocationFsxOpenZfApi(str, Enum):
    FMRS_SERVICE_CREATE_LOCATION_FSX_OPEN_ZFS = "FmrsService.CreateLocationFsxOpenZfs"

    __str__ = str.__str__


XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncLocationFsxOpenZfApi | str, open_enum_validator(XAmzTargetAwsDataSyncLocationFsxOpenZfApi)
]
