from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncLocationObjectStorageApi(str, Enum):
    FMRS_SERVICE_CREATE_LOCATION_OBJECT_STORAGE = "FmrsService.CreateLocationObjectStorage"

    __str__ = str.__str__


XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncLocationObjectStorageApi | str,
    open_enum_validator(XAmzTargetAwsDataSyncLocationObjectStorageApi),
]
