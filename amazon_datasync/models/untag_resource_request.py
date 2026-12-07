from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """Specifies the Amazon Resource Name (ARN) of the resource to remove the tags from."""

    keys: list[str] = Field(alias="Keys")
    """Specifies the keys in the tags that you want to remove."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    keys: list[str]
