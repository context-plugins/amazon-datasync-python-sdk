from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .azure_oidc_config import AzureOidcConfig, AzureOidcConfigDict


class AzureFederatedIdentityConfig(SdkBaseModel):
    aws_iam_role: Optional[str] = Field(default=UNSET, alias="AwsIamRole")
    """Specifies the ARN for an Amazon Web Services role that allows DataSync to invoke STS GetWebIdentityToken API on
    behalf of the customer account and to obtain Amazon Web Services STS JWT (web token)."""

    azure_oidc: Optional[AzureOidcConfig] = Field(default=UNSET, alias="AzureOidc")


class AzureFederatedIdentityConfigDict(TypedDict):
    aws_iam_role: NotRequired[str]
    azure_oidc: NotRequired[AzureOidcConfigDict]
