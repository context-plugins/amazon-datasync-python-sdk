from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GoogleOidcConfig(SdkBaseModel):
    project_name: str = Field(alias="ProjectName")
    """Human-readable project name (e.g. "my-project")."""

    project_number: str = Field(alias="ProjectNumber")
    """Numeric project ID as a string (e.g. "123456789")."""

    identity_pool_name: str = Field(alias="IdentityPoolName")
    """Human-readable pool name (e.g. "my-pool")."""

    identity_provider_name: str = Field(alias="IdentityProviderName")
    """Human-readable provider name (e.g. "my-oidc-provider")."""


class GoogleOidcConfigDict(TypedDict):
    project_name: str
    project_number: str
    identity_pool_name: str
    identity_provider_name: str
