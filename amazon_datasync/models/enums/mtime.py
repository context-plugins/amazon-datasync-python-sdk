from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mtime(str, Enum):
    """Specifies whether to preserve metadata indicating the last time that a file was written to before the PREPARING
    step of your task execution. This option is required when you need to run the a task more than once. PRESERVE
    (default) - Preserves original Mtime, which is recommended. NONE - Ignores Mtime. The following applies only to
    Basic mode tasks: If Mtime is set to PRESERVE, Atime must be set to BEST_EFFORT. If Mtime is set to NONE, Atime must
    also be set to NONE. Enhanced mode tasks don't support Mtime set to NONE."""

    NONE = "NONE"
    PRESERVE = "PRESERVE"

    __str__ = str.__str__


MtimeOrStr: TypeAlias = Annotated[Mtime | str, open_enum_validator(Mtime)]
