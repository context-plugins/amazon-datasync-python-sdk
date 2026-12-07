from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3StorageClassUpdateLocationS3Request(str, Enum):
    """Specifies the storage class that you want your objects to use when Amazon S3 is a transfer destination. For
    buckets in Amazon Web Services Regions, the storage class defaults to STANDARD. For buckets on Outposts, the storage
    class defaults to OUTPOSTS. For more information, see Storage class considerations with Amazon S3 transfers."""

    STANDARD = "STANDARD"
    STANDARD_IA = "STANDARD_IA"
    ONEZONE_IA = "ONEZONE_IA"
    INTELLIGENT_TIERING = "INTELLIGENT_TIERING"
    GLACIER = "GLACIER"
    DEEP_ARCHIVE = "DEEP_ARCHIVE"
    OUTPOSTS = "OUTPOSTS"
    GLACIER_INSTANT_RETRIEVAL = "GLACIER_INSTANT_RETRIEVAL"

    __str__ = str.__str__


S3StorageClassUpdateLocationS3RequestOrStr: TypeAlias = Annotated[
    S3StorageClassUpdateLocationS3Request | str, open_enum_validator(S3StorageClassUpdateLocationS3Request)
]
