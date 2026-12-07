from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLocationAzureBlob(str, Enum):
    FMRS_SERVICE_UPDATE_LOCATION_AZURE_BLOB = "FmrsService.UpdateLocationAzureBlob"

    __str__ = str.__str__


XAmzTargetUpdateLocationAzureBlobOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLocationAzureBlob | str, open_enum_validator(XAmzTargetUpdateLocationAzureBlob)
]
