from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataSyncLocationAzureBlobApi(str, Enum):
    FMRS_SERVICE_CREATE_LOCATION_AZURE_BLOB = "FmrsService.CreateLocationAzureBlob"

    __str__ = str.__str__


XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataSyncLocationAzureBlobApi | str, open_enum_validator(XAmzTargetAwsDataSyncLocationAzureBlobApi)
]
