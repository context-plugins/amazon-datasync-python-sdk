from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.prepare_status import PrepareStatusOrStr
from .enums.transfer_status import TransferStatusOrStr
from .enums.verify_status import VerifyStatusOrStr


class TaskExecutionResultDetail(SdkBaseModel):
    prepare_duration: Optional[int] = Field(default=UNSET, alias="PrepareDuration")
    """The time in milliseconds that your task execution was in the PREPARING step. For more information, see Task
    execution statuses. For Enhanced mode tasks, the value is always 0. For more information, see How DataSync prepares
    your data transfer."""

    prepare_status: Optional[PrepareStatusOrStr] = Field(default=UNSET, alias="PrepareStatus")
    """The status of the PREPARING step for your task execution. For more information, see Task execution statuses."""

    total_duration: Optional[int] = Field(default=UNSET, alias="TotalDuration")
    """The time in milliseconds that your task execution ran."""

    transfer_duration: Optional[int] = Field(default=UNSET, alias="TransferDuration")
    """The time in milliseconds that your task execution was in the TRANSFERRING step. For more information, see Task
    execution statuses. For Enhanced mode tasks, the value is always 0. For more information, see How DataSync transfers
    your data."""

    transfer_status: Optional[TransferStatusOrStr] = Field(default=UNSET, alias="TransferStatus")
    """The status of the TRANSFERRING step for your task execution. For more information, see Task execution
    statuses."""

    verify_duration: Optional[int] = Field(default=UNSET, alias="VerifyDuration")
    """The time in milliseconds that your task execution was in the VERIFYING step. For more information, see Task
    execution statuses. For Enhanced mode tasks, the value is always 0. For more information, see How DataSync verifies
    your data's integrity."""

    verify_status: Optional[VerifyStatusOrStr] = Field(default=UNSET, alias="VerifyStatus")
    """The status of the VERIFYING step for your task execution. For more information, see Task execution statuses."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """An error that DataSync encountered during your task execution. You can use this information to help troubleshoot
    issues."""

    error_detail: Optional[str] = Field(default=UNSET, alias="ErrorDetail")
    """The detailed description of an error that DataSync encountered during your task execution. You can use this
    information to help troubleshoot issues."""


class TaskExecutionResultDetailDict(TypedDict):
    prepare_duration: NotRequired[int]
    prepare_status: NotRequired[PrepareStatusOrStr]
    total_duration: NotRequired[int]
    transfer_duration: NotRequired[int]
    transfer_status: NotRequired[TransferStatusOrStr]
    verify_duration: NotRequired[int]
    verify_status: NotRequired[VerifyStatusOrStr]
    error_code: NotRequired[str]
    error_detail: NotRequired[str]
