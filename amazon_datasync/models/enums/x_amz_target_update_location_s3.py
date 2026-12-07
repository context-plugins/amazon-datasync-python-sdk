from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLocationS3(str, Enum):
    FMRS_SERVICE_UPDATE_LOCATION_S3 = "FmrsService.UpdateLocationS3"

    __str__ = str.__str__


XAmzTargetUpdateLocationS3OrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLocationS3 | str, open_enum_validator(XAmzTargetUpdateLocationS3)
]
