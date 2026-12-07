from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .google_oidc_config import GoogleOidcConfig, GoogleOidcConfigDict


class ObjectStorageExternalIdentityConfig(SdkBaseModel):
    google_oidc: Optional[GoogleOidcConfig] = Field(default=UNSET, alias="GoogleOidc")


class ObjectStorageExternalIdentityConfigDict(TypedDict):
    google_oidc: NotRequired[GoogleOidcConfigDict]
