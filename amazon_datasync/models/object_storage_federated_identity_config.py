from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .object_storage_external_identity_config import (
    ObjectStorageExternalIdentityConfig,
    ObjectStorageExternalIdentityConfigDict,
)


class ObjectStorageFederatedIdentityConfig(SdkBaseModel):
    aws_iam_role: Optional[str] = Field(default=UNSET, alias="AwsIamRole")
    """Specifies the ARN for an Amazon Web Services role that allows DataSync to invoke STS GetWebIdentityToken API on
    behalf of the customer account and to obtain Amazon Web Services STS JWT (web token)."""

    external_identity: Optional[ObjectStorageExternalIdentityConfig] = Field(default=UNSET, alias="ExternalIdentity")


class ObjectStorageFederatedIdentityConfigDict(TypedDict):
    aws_iam_role: NotRequired[str]
    external_identity: NotRequired[ObjectStorageExternalIdentityConfigDict]
