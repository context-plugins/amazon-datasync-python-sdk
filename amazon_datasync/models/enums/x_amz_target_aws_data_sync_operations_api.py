from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncOperationsApi(str, Enum):
    FMRS_SERVICE_DESCRIBE_LOCATION_S3 = "FmrsService.DescribeLocationS3"

    __str__ = str.__str__


XAmzTargetAwsDataSyncOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncOperationsApi | str, open_enum_validator(XAmzTargetAwsDataSyncOperationsApi)
]
