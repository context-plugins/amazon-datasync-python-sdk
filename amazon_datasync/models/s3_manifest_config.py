from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3ManifestConfig(SdkBaseModel):
    manifest_object_path: str = Field(alias="ManifestObjectPath")
    """Specifies the Amazon S3 object key of your manifest. This can include a prefix (for example,
    prefix/my-manifest.csv)."""

    bucket_access_role_arn: str = Field(alias="BucketAccessRoleArn")
    """Specifies the Identity and Access Management (IAM) role that allows DataSync to access your manifest. For more
    information, see Providing DataSync access to your manifest."""

    s3_bucket_arn: str = Field(alias="S3BucketArn")
    """Specifies the Amazon Resource Name (ARN) of the S3 bucket where you're hosting your manifest."""

    manifest_object_version_id: Optional[str] = Field(default=UNSET, alias="ManifestObjectVersionId")
    """Specifies the object version ID of the manifest that you want DataSync to use. If you don't set this, DataSync
    uses the latest version of the object."""


class S3ManifestConfigDict(TypedDict):
    manifest_object_path: str
    bucket_access_role_arn: str
    s3_bucket_arn: str
    manifest_object_version_id: NotRequired[str]
