from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3StorageClassAwsDataSyncOperationsApi(str, Enum):
    """When Amazon S3 is a destination location, this is the storage class that you chose for your objects. Some storage
    classes have behaviors that can affect your Amazon S3 storage costs. For more information, see Storage class
    considerations with Amazon S3 transfers."""

    STANDARD = "STANDARD"
    STANDARD_IA = "STANDARD_IA"
    ONEZONE_IA = "ONEZONE_IA"
    INTELLIGENT_TIERING = "INTELLIGENT_TIERING"
    GLACIER = "GLACIER"
    DEEP_ARCHIVE = "DEEP_ARCHIVE"
    OUTPOSTS = "OUTPOSTS"
    GLACIER_INSTANT_RETRIEVAL = "GLACIER_INSTANT_RETRIEVAL"

    __str__ = str.__str__


S3StorageClassAwsDataSyncOperationsApiOrStr: TypeAlias = Annotated[
    S3StorageClassAwsDataSyncOperationsApi | str, open_enum_validator(S3StorageClassAwsDataSyncOperationsApi)
]
