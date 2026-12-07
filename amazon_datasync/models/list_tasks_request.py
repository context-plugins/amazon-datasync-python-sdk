from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_filter import TaskFilter, TaskFilterDict


class ListTasksRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of tasks to return."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An opaque string that indicates the position at which to begin the next list of tasks."""

    filters: Optional[list[TaskFilter]] = Field(default=UNSET, alias="Filters")
    """You can use API filters to narrow down the list of resources returned by ListTasks. For example, to retrieve all
    tasks on a specific source location, you can use ListTasks with filter name LocationId and Operator Equals with the
    ARN for the location."""


class ListTasksRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[TaskFilterDict]]
