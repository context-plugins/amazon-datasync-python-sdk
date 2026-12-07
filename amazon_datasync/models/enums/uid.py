from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Uid(str, Enum):
    """Specifies the POSIX user ID (UID) of the file's owner. INT_VALUE (default) - Preserves the integer value of UID
    and group ID (GID), which is recommended. NONE - Ignores UID and GID. For more information, see Metadata copied by
    DataSync."""

    NONE = "NONE"
    INT_VALUE = "INT_VALUE"
    NAME = "NAME"
    BOTH = "BOTH"

    __str__ = str.__str__


UidOrStr: TypeAlias = Annotated[Uid | str, open_enum_validator(Uid)]
