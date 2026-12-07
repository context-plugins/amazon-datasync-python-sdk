from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateTaskResponse(SdkBaseModel):
    task_arn: Optional[str] = Field(default=UNSET, alias="TaskArn")
    """The Amazon Resource Name (ARN) of the task."""


class CreateTaskResponseDict(TypedDict):
    task_arn: NotRequired[str]
