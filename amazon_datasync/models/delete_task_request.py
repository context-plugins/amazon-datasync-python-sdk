from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTaskRequest(SdkBaseModel):
    task_arn: str = Field(alias="TaskArn")
    """Specifies the Amazon Resource Name (ARN) of the task that you want to delete."""


class DeleteTaskRequestDict(TypedDict):
    task_arn: str
