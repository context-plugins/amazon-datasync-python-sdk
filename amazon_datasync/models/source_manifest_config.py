from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_manifest_config import S3ManifestConfig, S3ManifestConfigDict


class SourceManifestConfig(SdkBaseModel):
    s3: S3ManifestConfig = Field(alias="S3")


class SourceManifestConfigDict(TypedDict):
    s3: S3ManifestConfigDict
