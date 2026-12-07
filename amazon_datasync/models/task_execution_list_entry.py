from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_task_execution_list_entry import StatusTaskExecutionListEntryOrStr
from .enums.task_mode_variant_xvirzk import TaskModeVariantXvirzkOrStr


class TaskExecutionListEntry(SdkBaseModel):
    task_execution_arn: Optional[str] = Field(default=UNSET, alias="TaskExecutionArn")
    """The Amazon Resource Name (ARN) of a task execution."""

    status: Optional[StatusTaskExecutionListEntryOrStr] = Field(default=UNSET, alias="Status")
    """The status of a task execution. For more information, see Task execution statuses."""

    task_mode: Optional[TaskModeVariantXvirzkOrStr] = Field(default=UNSET, alias="TaskMode")
    """The task mode that you're using. For more information, see Choosing a task mode for your data transfer."""


class TaskExecutionListEntryDict(TypedDict):
    task_execution_arn: NotRequired[str]
    status: NotRequired[StatusTaskExecutionListEntryOrStr]
    task_mode: NotRequired[TaskModeVariantXvirzkOrStr]
