from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.filter_type import FilterTypeOrStr


class FilterRule(SdkBaseModel):
    filter_type: Optional[FilterTypeOrStr] = Field(default=UNSET, alias="FilterType")
    """The type of filter rule to apply. DataSync only supports the SIMPLE_PATTERN rule type."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """A single filter string that consists of the patterns to include or exclude. The patterns are delimited by "|"
    (that is, a pipe), for example: /folder1|/folder2"""


class FilterRuleDict(TypedDict):
    filter_type: NotRequired[FilterTypeOrStr]
    value: NotRequired[str]
