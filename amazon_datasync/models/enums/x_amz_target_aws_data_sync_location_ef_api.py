from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncLocationEfApi(str, Enum):
    FMRS_SERVICE_CREATE_LOCATION_EFS = "FmrsService.CreateLocationEfs"

    __str__ = str.__str__


XAmzTargetAwsDataSyncLocationEfApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncLocationEfApi | str, open_enum_validator(XAmzTargetAwsDataSyncLocationEfApi)
]
