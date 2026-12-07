from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeTaskRequest(SdkBaseModel):
    task_arn: str = Field(alias="TaskArn")
    """Specifies the Amazon Resource Name (ARN) of the transfer task that you want information about."""


class DescribeTaskRequestDict(TypedDict):
    task_arn: str
