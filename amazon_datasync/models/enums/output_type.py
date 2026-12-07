from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputType(str, Enum):
    """Specifies the type of task report that you want: SUMMARY_ONLY: Provides necessary details about your task,
    including the number of files, objects, and directories transferred and transfer duration. STANDARD: Provides
    complete details about your task, including a full list of files, objects, and directories that were transferred,
    skipped, verified, and more."""

    SUMMARY_ONLY = "SUMMARY_ONLY"
    STANDARD = "STANDARD"

    __str__ = str.__str__


OutputTypeOrStr: TypeAlias = Annotated[OutputType | str, open_enum_validator(OutputType)]
