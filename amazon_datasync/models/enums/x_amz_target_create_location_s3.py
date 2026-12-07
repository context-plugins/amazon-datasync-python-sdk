from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateLocationS3(str, Enum):
    FMRS_SERVICE_CREATE_LOCATION_S3 = "FmrsService.CreateLocationS3"

    __str__ = str.__str__


XAmzTargetCreateLocationS3OrStr: TypeAlias = Annotated[
    XAmzTargetCreateLocationS3 | str, open_enum_validator(XAmzTargetCreateLocationS3)
]
