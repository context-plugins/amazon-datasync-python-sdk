from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessTier(str, Enum):
    """Specifies the access tier that you want your objects or files transferred into. This only applies when using the
    location as a transfer destination. For more information, see Access tiers."""

    HOT = "HOT"
    COOL = "COOL"
    ARCHIVE = "ARCHIVE"

    __str__ = str.__str__


AccessTierOrStr: TypeAlias = Annotated[AccessTier | str, open_enum_validator(AccessTier)]
