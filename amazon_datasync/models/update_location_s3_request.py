from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.s3_storage_class_update_location_s3_request import S3StorageClassUpdateLocationS3RequestOrStr
from .s3_config import S3Config, S3ConfigDict


class UpdateLocationS3Request(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the Amazon Resource Name (ARN) of the Amazon S3 transfer location that you're updating."""

    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a prefix in the S3 bucket that DataSync reads from or writes to (depending on whether the bucket is a
    source or destination location). DataSync can't transfer objects with a prefix that begins with a slash (/) or
    includes //, /./, or /../ patterns. For example: /photos photos//2006/January photos/./2006/February
    photos/../2006/March"""

    s3_storage_class: Optional[S3StorageClassUpdateLocationS3RequestOrStr] = Field(
        default=UNSET, alias="S3StorageClass"
    )
    """Specifies the storage class that you want your objects to use when Amazon S3 is a transfer destination. For
    buckets in Amazon Web Services Regions, the storage class defaults to STANDARD. For buckets on Outposts, the storage
    class defaults to OUTPOSTS. For more information, see Storage class considerations with Amazon S3 transfers."""

    s3_config: Optional[S3Config] = Field(default=UNSET, alias="S3Config")


class UpdateLocationS3RequestDict(TypedDict):
    location_arn: str
    subdirectory: NotRequired[str]
    s3_storage_class: NotRequired[S3StorageClassUpdateLocationS3RequestOrStr]
    s3_config: NotRequired[S3ConfigDict]
