from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .location_filter import LocationFilter, LocationFilterDict


class ListLocationsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of locations to return."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An opaque string that indicates the position at which to begin the next list of locations."""

    filters: Optional[list[LocationFilter]] = Field(default=UNSET, alias="Filters")
    """You can use API filters to narrow down the list of resources returned by ListLocations. For example, to retrieve
    all tasks on a specific source location, you can use ListLocations with filter name LocationType S3 and Operator
    Equals."""


class ListLocationsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[LocationFilterDict]]
