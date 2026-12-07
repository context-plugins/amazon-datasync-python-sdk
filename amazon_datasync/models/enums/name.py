from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Name(str, Enum):
    """The name of the filter being used. Each API call supports a list of filters that are available for it. For
    example, LocationId for ListTasks."""

    LOCATION_ID = "LocationId"
    CREATION_TIME = "CreationTime"

    __str__ = str.__str__


NameOrStr: TypeAlias = Annotated[Name | str, open_enum_validator(Name)]
