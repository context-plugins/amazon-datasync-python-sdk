from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.s3_storage_class import S3StorageClassOrStr
from .s3_config import S3Config, S3ConfigDict
from .tag_list_entry import TagListEntry, TagListEntryDict


class CreateLocationS3Request(SdkBaseModel):
    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a prefix in the S3 bucket that DataSync reads from or writes to (depending on whether the bucket is a
    source or destination location). DataSync can't transfer objects with a prefix that begins with a slash (/) or
    includes //, /./, or /../ patterns. For example: /photos photos//2006/January photos/./2006/February
    photos/../2006/March"""

    s3_bucket_arn: str = Field(alias="S3BucketArn")
    """Specifies the ARN of the S3 bucket that you want to use as a location. (When creating your DataSync task later,
    you specify whether this location is a transfer source or destination.) If your S3 bucket is located on an Outposts
    resource, you must specify an Amazon S3 access point. For more information, see Managing data access with Amazon S3
    access points in the Amazon S3 User Guide."""

    s3_storage_class: Optional[S3StorageClassOrStr] = Field(default=UNSET, alias="S3StorageClass")
    """Specifies the storage class that you want your objects to use when Amazon S3 is a transfer destination. For
    buckets in Amazon Web Services Regions, the storage class defaults to STANDARD. For buckets on Outposts, the storage
    class defaults to OUTPOSTS. For more information, see Storage class considerations with Amazon S3 transfers."""

    s3_config: S3Config = Field(alias="S3Config")
    agent_arns: Optional[list[str]] = Field(default=UNSET, alias="AgentArns")
    """(Amazon S3 on Outposts only) Specifies the Amazon Resource Name (ARN) of the DataSync agent on your Outpost. For
    more information, see Deploy your DataSync agent on Outposts."""

    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We
    recommend creating at least a name tag for your transfer location."""


class CreateLocationS3RequestDict(TypedDict):
    subdirectory: NotRequired[str]
    s3_bucket_arn: str
    s3_storage_class: NotRequired[S3StorageClassOrStr]
    s3_config: S3ConfigDict
    agent_arns: NotRequired[list[str]]
    tags: NotRequired[list[TagListEntryDict]]
