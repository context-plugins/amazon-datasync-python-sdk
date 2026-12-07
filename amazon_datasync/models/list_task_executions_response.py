from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_execution_list_entry import TaskExecutionListEntry, TaskExecutionListEntryDict


class ListTaskExecutionsResponse(SdkBaseModel):
    task_executions: Optional[list[TaskExecutionListEntry]] = Field(default=UNSET, alias="TaskExecutions")
    """A list of the task's executions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The opaque string that indicates the position to begin the next list of results in the response."""


class ListTaskExecutionsResponseDict(TypedDict):
    task_executions: NotRequired[list[TaskExecutionListEntryDict]]
    next_token: NotRequired[str]
