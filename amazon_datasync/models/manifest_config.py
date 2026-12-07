from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr
from .enums.format import FormatOrStr
from .source_manifest_config import SourceManifestConfig, SourceManifestConfigDict


class ManifestConfig(SdkBaseModel):
    action: Optional[ActionOrStr] = Field(default=UNSET, alias="Action")
    """Specifies what DataSync uses the manifest for."""

    format: Optional[FormatOrStr] = Field(default=UNSET, alias="Format")
    """Specifies the file format of your manifest. For more information, see Creating a manifest."""

    source: Optional[SourceManifestConfig] = Field(default=UNSET, alias="Source")


class ManifestConfigDict(TypedDict):
    action: NotRequired[ActionOrStr]
    format: NotRequired[FormatOrStr]
    source: NotRequired[SourceManifestConfigDict]
