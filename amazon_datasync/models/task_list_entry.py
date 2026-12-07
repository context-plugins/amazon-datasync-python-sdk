from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_task_list_entry import StatusTaskListEntryOrStr
from .enums.task_mode_variant_xvirzk import TaskModeVariantXvirzkOrStr


class TaskListEntry(SdkBaseModel):
    task_arn: Optional[str] = Field(default=UNSET, alias="TaskArn")
    """The Amazon Resource Name (ARN) of the task."""

    status: Optional[StatusTaskListEntryOrStr] = Field(default=UNSET, alias="Status")
    """The status of the task."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the task."""

    task_mode: Optional[TaskModeVariantXvirzkOrStr] = Field(default=UNSET, alias="TaskMode")
    """The task mode that you're using. For more information, see Choosing a task mode for your data transfer."""


class TaskListEntryDict(TypedDict):
    task_arn: NotRequired[str]
    status: NotRequired[StatusTaskListEntryOrStr]
    name: NotRequired[str]
    task_mode: NotRequired[TaskModeVariantXvirzkOrStr]
