from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomSecretConfig(SdkBaseModel):
    secret_arn: Optional[str] = Field(default=UNSET, alias="SecretArn")
    """Specifies the ARN for an Secrets Manager secret."""

    secret_access_role_arn: Optional[str] = Field(default=UNSET, alias="SecretAccessRoleArn")
    """Specifies the ARN for the Identity and Access Management role that DataSync uses to access the secret specified
    for SecretArn."""


class CustomSecretConfigDict(TypedDict):
    secret_arn: NotRequired[str]
    secret_access_role_arn: NotRequired[str]
