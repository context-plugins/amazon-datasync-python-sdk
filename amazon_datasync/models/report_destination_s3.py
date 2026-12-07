from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReportDestinationS3(SdkBaseModel):
    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies a bucket prefix for your report."""

    s3_bucket_arn: str = Field(alias="S3BucketArn")
    """Specifies the ARN of the S3 bucket where DataSync uploads your report."""

    bucket_access_role_arn: str = Field(alias="BucketAccessRoleArn")
    """Specifies the Amazon Resource Name (ARN) of the IAM policy that allows DataSync to upload a task report to your
    S3 bucket. For more information, see Allowing DataSync to upload a task report to an Amazon S3 bucket."""


class ReportDestinationS3Dict(TypedDict):
    subdirectory: NotRequired[str]
    s3_bucket_arn: str
    bucket_access_role_arn: str
