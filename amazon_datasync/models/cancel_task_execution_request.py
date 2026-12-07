from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelTaskExecutionRequest(SdkBaseModel):
    task_execution_arn: str = Field(alias="TaskExecutionArn")
    """The Amazon Resource Name (ARN) of the task execution to stop."""


class CancelTaskExecutionRequestDict(TypedDict):
    task_execution_arn: str
