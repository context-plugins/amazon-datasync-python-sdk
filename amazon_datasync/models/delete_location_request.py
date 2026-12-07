from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLocationRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """The Amazon Resource Name (ARN) of the location to delete."""


class DeleteLocationRequestDict(TypedDict):
    location_arn: str
