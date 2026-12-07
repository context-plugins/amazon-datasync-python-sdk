from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .location_list_entry import LocationListEntry, LocationListEntryDict


class ListLocationsResponse(SdkBaseModel):
    locations: Optional[list[LocationListEntry]] = Field(default=UNSET, alias="Locations")
    """An array that contains a list of locations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An opaque string that indicates the position at which to begin returning the next list of locations."""


class ListLocationsResponseDict(TypedDict):
    locations: NotRequired[list[LocationListEntryDict]]
    next_token: NotRequired[str]
