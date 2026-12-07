from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Gid(str, Enum):
    """Specifies the POSIX group ID (GID) of the file's owners. INT_VALUE (default) - Preserves the integer value of
    user ID (UID) and GID, which is recommended. NONE - Ignores UID and GID. For more information, see Understanding how
    DataSync handles file and object metadata."""

    NONE = "NONE"
    INT_VALUE = "INT_VALUE"
    NAME = "NAME"
    BOTH = "BOTH"

    __str__ = str.__str__


GidOrStr: TypeAlias = Annotated[Gid | str, open_enum_validator(Gid)]
