from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartTaskExecutionResponse(SdkBaseModel):
    task_execution_arn: Optional[str] = Field(default=UNSET, alias="TaskExecutionArn")
    """The ARN of the running task execution."""


class StartTaskExecutionResponseDict(TypedDict):
    task_execution_arn: NotRequired[str]
