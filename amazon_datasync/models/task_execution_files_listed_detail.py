from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskExecutionFilesListedDetail(SdkBaseModel):
    at_source: Optional[int] = Field(default=UNSET, alias="AtSource")
    """The number of files or objects that DataSync finds at your source location. With a manifest, DataSync lists only
    what's in your manifest (and not everything at your source location). With an include filter, DataSync lists only
    what matches the filter at your source location. With an exclude filter, DataSync lists everything at your source
    location before applying the filter."""

    at_destination_for_delete: Optional[int] = Field(default=UNSET, alias="AtDestinationForDelete")
    """The number of files or objects that DataSync finds at your destination location. This counter is only applicable
    if you configure your task to delete data in the destination that isn't in the source."""


class TaskExecutionFilesListedDetailDict(TypedDict):
    at_source: NotRequired[int]
    at_destination_for_delete: NotRequired[int]
