from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskExecutionFilesFailedDetail(SdkBaseModel):
    prepare: Optional[int] = Field(default=UNSET, alias="Prepare")
    """The number of files or objects that DataSync fails to prepare during your task execution."""

    transfer: Optional[int] = Field(default=UNSET, alias="Transfer")
    """The number of files or objects that DataSync fails to transfer during your task execution."""

    verify: Optional[int] = Field(default=UNSET, alias="Verify")
    """The number of files or objects that DataSync fails to verify during your task execution."""

    delete: Optional[int] = Field(default=UNSET, alias="Delete")
    """The number of files or objects that DataSync fails to delete during your task execution."""


class TaskExecutionFilesFailedDetailDict(TypedDict):
    prepare: NotRequired[int]
    transfer: NotRequired[int]
    verify: NotRequired[int]
    delete: NotRequired[int]
