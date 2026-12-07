from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeTaskExecutionRequest(SdkBaseModel):
    task_execution_arn: str = Field(alias="TaskExecutionArn")
    """Specifies the Amazon Resource Name (ARN) of the task execution that you want information about."""


class DescribeTaskExecutionRequestDict(TypedDict):
    task_execution_arn: str
