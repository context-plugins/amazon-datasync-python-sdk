from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedSecretConfig(SdkBaseModel):
    secret_arn: Optional[str] = Field(default=UNSET, alias="SecretArn")
    """Specifies the ARN for an Secrets Manager secret."""


class ManagedSecretConfigDict(TypedDict):
    secret_arn: NotRequired[str]
