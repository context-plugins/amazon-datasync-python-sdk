from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskExecutionFoldersFailedDetail(SdkBaseModel):
    list_: Optional[int] = Field(default=UNSET, alias="List")
    """The number of directories that DataSync fails to list during your task execution."""

    prepare: Optional[int] = Field(default=UNSET, alias="Prepare")
    """The number of directories that DataSync fails to prepare during your task execution."""

    transfer: Optional[int] = Field(default=UNSET, alias="Transfer")
    """The number of directories that DataSync fails to transfer during your task execution."""

    verify: Optional[int] = Field(default=UNSET, alias="Verify")
    """The number of directories that DataSync fails to verify during your task execution."""

    delete: Optional[int] = Field(default=UNSET, alias="Delete")
    """The number of directories that DataSync fails to delete during your task execution."""


class TaskExecutionFoldersFailedDetailDict(TypedDict):
    list_: NotRequired[int]
    prepare: NotRequired[int]
    transfer: NotRequired[int]
    verify: NotRequired[int]
    delete: NotRequired[int]
