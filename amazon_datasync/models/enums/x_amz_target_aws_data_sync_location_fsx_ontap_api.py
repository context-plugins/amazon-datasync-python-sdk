from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncLocationFsxOntapApi(str, Enum):
    FMRS_SERVICE_CREATE_LOCATION_FSX_ONTAP = "FmrsService.CreateLocationFsxOntap"

    __str__ = str.__str__


XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncLocationFsxOntapApi | str, open_enum_validator(XAmzTargetAwsDataSyncLocationFsxOntapApi)
]
