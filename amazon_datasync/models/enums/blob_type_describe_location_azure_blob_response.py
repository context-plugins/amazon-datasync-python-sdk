from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlobTypeDescribeLocationAzureBlobResponse(str, Enum):
    """The type of blob that you want your objects or files to be when transferring them into Azure Blob Storage.
    Currently, DataSync only supports moving data into Azure Blob Storage as block blobs. For more information on blob
    types, see the Azure Blob Storage documentation."""

    BLOCK = "BLOCK"

    __str__ = str.__str__


BlobTypeDescribeLocationAzureBlobResponseOrStr: TypeAlias = Annotated[
    BlobTypeDescribeLocationAzureBlobResponse | str, open_enum_validator(BlobTypeDescribeLocationAzureBlobResponse)
]
