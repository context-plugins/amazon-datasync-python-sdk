from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTaskExecutionsRequest(SdkBaseModel):
    task_arn: Optional[str] = Field(default=UNSET, alias="TaskArn")
    """Specifies the Amazon Resource Name (ARN) of the task that you want execution information about."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specifies how many results you want in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specifies an opaque string that indicates the position at which to begin the next list of results in the
    response."""


class ListTaskExecutionsRequestDict(TypedDict):
    task_arn: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
