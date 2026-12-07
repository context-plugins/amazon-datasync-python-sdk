from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Atime(str, Enum):
    """Specifies whether to preserve metadata indicating the last time a file was read or written to. The behavior of
    Atime isn't fully standard across platforms, so DataSync can only do this on a best-effort basis. BEST_EFFORT
    (default) - DataSync attempts to preserve the original Atime attribute on all source files (that is, the version
    before the PREPARING steps of the task execution). This option is recommended. NONE - Ignores Atime. The following
    applies only to Basic mode tasks: If Atime is set to BEST_EFFORT, Mtime must be set to PRESERVE. If Atime is set to
    NONE, Mtime must also be NONE. Enha"""

    NONE = "NONE"
    BEST_EFFORT = "BEST_EFFORT"

    __str__ = str.__str__


AtimeOrStr: TypeAlias = Annotated[Atime | str, open_enum_validator(Atime)]
