from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BlobType(str, Enum):
    """Specifies the type of blob that you want your objects or files to be when transferring them into Azure Blob
    Storage. Currently, DataSync only supports moving data into Azure Blob Storage as block blobs. For more information
    on blob types, see the Azure Blob Storage documentation."""

    BLOCK = "BLOCK"

    __str__ = str.__str__


BlobTypeOrStr: TypeAlias = Annotated[BlobType | str, open_enum_validator(BlobType)]
