from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PosixPermissions(str, Enum):
    """Specifies which users or groups can access a file for a specific purpose such as reading, writing, or execution
    of the file. For more information, see Understanding how DataSync handles file and object metadata. PRESERVE
    (default) - Preserves POSIX-style permissions, which is recommended. NONE - Ignores POSIX-style permissions.
    DataSync can preserve extant permissions of a source location."""

    NONE = "NONE"
    PRESERVE = "PRESERVE"

    __str__ = str.__str__


PosixPermissionsOrStr: TypeAlias = Annotated[PosixPermissions | str, open_enum_validator(PosixPermissions)]
