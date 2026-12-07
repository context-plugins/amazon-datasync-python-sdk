from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilterType(str, Enum):
    """The type of filter rule to apply. DataSync only supports the SIMPLE_PATTERN rule type."""

    SIMPLE_PATTERN = "SIMPLE_PATTERN"

    __str__ = str.__str__


FilterTypeOrStr: TypeAlias = Annotated[FilterType | str, open_enum_validator(FilterType)]
