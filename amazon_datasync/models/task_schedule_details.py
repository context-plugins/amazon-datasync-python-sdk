from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.disabled_by import DisabledByOrStr


class TaskScheduleDetails(SdkBaseModel):
    status_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StatusUpdateTime")
    """Indicates the last time the status of your task schedule changed. For example, if DataSync automatically disables
    your schedule because of a repeated error, you can see when the schedule was disabled."""

    disabled_reason: Optional[str] = Field(default=UNSET, alias="DisabledReason")
    """Provides a reason if the task schedule is disabled. If your schedule is disabled by USER, you see a Manually
    disabled by user. message. If your schedule is disabled by SERVICE, you see an error message to help you understand
    why the task keeps failing. For information on resolving DataSync errors, see Troubleshooting issues with DataSync
    transfers."""

    disabled_by: Optional[DisabledByOrStr] = Field(default=UNSET, alias="DisabledBy")
    """Indicates how your task schedule was disabled. USER - Your schedule was manually disabled by using the UpdateTask
    operation or DataSync console. SERVICE - Your schedule was automatically disabled by DataSync because the task
    failed repeatedly with the same error."""


class TaskScheduleDetailsDict(TypedDict):
    status_update_time: NotRequired[RFC3339DateTime]
    disabled_reason: NotRequired[str]
    disabled_by: NotRequired[DisabledByOrStr]
