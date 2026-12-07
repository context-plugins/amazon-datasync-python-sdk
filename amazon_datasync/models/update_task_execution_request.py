from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .options import Options, OptionsDict


class UpdateTaskExecutionRequest(SdkBaseModel):
    task_execution_arn: str = Field(alias="TaskExecutionArn")
    """Specifies the Amazon Resource Name (ARN) of the task execution that you're updating."""

    options: Options = Field(alias="Options")


class UpdateTaskExecutionRequestDict(TypedDict):
    task_execution_arn: str
    options: OptionsDict
