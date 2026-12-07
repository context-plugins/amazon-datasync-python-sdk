from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.s3_storage_class_aws_data_sync_operations_api import S3StorageClassAwsDataSyncOperationsApiOrStr
from .s3_config import S3Config, S3ConfigDict


class DescribeLocationS3Response(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the Amazon S3 location."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """The URL of the Amazon S3 location that was described."""

    s3_storage_class: Optional[S3StorageClassAwsDataSyncOperationsApiOrStr] = Field(
        default=UNSET, alias="S3StorageClass"
    )
    """When Amazon S3 is a destination location, this is the storage class that you chose for your objects. Some storage
    classes have behaviors that can affect your Amazon S3 storage costs. For more information, see Storage class
    considerations with Amazon S3 transfers."""

    s3_config: Optional[S3Config] = Field(default=UNSET, alias="S3Config")
    agent_arns: Optional[list[str]] = Field(default=UNSET, alias="AgentArns")
    """The ARNs of the DataSync agents deployed on your Outpost when using working with Amazon S3 on Outposts. For more
    information, see Deploy your DataSync agent on Outposts."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that the Amazon S3 location was created."""


class DescribeLocationS3ResponseDict(TypedDict):
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
    s3_storage_class: NotRequired[S3StorageClassAwsDataSyncOperationsApiOrStr]
    s3_config: NotRequired[S3ConfigDict]
    agent_arns: NotRequired[list[str]]
    creation_time: NotRequired[RFC3339DateTime]
