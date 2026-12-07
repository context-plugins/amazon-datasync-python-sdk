from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncLocationNfApi(str, Enum):
    FMRS_SERVICE_CREATE_LOCATION_NFS = "FmrsService.CreateLocationNfs"

    __str__ = str.__str__


XAmzTargetAwsDataSyncLocationNfApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncLocationNfApi | str, open_enum_validator(XAmzTargetAwsDataSyncLocationNfApi)
]
