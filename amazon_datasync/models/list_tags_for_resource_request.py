from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """Specifies the Amazon Resource Name (ARN) of the resource that you want tag information on."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specifies how many results that you want in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specifies an opaque string that indicates the position to begin the next list of results in the response."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
