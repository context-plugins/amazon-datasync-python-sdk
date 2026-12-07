from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AzureOidcConfig(SdkBaseModel):
    tenant_id: str = Field(alias="TenantId")
    """Azure tenant ID string."""

    client_id: str = Field(alias="ClientId")
    """Azure client ID string."""


class AzureOidcConfigDict(TypedDict):
    tenant_id: str
    client_id: str
