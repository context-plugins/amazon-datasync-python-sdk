from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_list_entry import TaskListEntry, TaskListEntryDict


class ListTasksResponse(SdkBaseModel):
    tasks: Optional[list[TaskListEntry]] = Field(default=UNSET, alias="Tasks")
    """A list of all the tasks that are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An opaque string that indicates the position at which to begin returning the next list of tasks."""


class ListTasksResponseDict(TypedDict):
    tasks: NotRequired[list[TaskListEntryDict]]
    next_token: NotRequired[str]
