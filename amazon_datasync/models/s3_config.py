from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3Config(SdkBaseModel):
    bucket_access_role_arn: str = Field(alias="BucketAccessRoleArn")
    """Specifies the ARN of the IAM role that DataSync uses to access your S3 bucket."""


class S3ConfigDict(TypedDict):
    bucket_access_role_arn: str
