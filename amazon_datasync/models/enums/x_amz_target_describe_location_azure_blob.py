from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLocationAzureBlob(str, Enum):
    FMRS_SERVICE_DESCRIBE_LOCATION_AZURE_BLOB = "FmrsService.DescribeLocationAzureBlob"

    __str__ = str.__str__


XAmzTargetDescribeLocationAzureBlobOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLocationAzureBlob | str, open_enum_validator(XAmzTargetDescribeLocationAzureBlob)
]
