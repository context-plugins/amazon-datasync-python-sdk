from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReportLevelReportOverride(str, Enum):
    """Specifies whether your task report includes errors only or successes and errors. For example, your report might
    mostly include only what didn't go well in your transfer (ERRORS_ONLY). At the same time, you want to verify that
    your task filter is working correctly. In this situation, you can get a list of what files DataSync successfully
    skipped and if something transferred that you didn't to transfer (SUCCESSES_AND_ERRORS)."""

    ERRORS_ONLY = "ERRORS_ONLY"
    SUCCESSES_AND_ERRORS = "SUCCESSES_AND_ERRORS"

    __str__ = str.__str__


ReportLevelReportOverrideOrStr: TypeAlias = Annotated[
    ReportLevelReportOverride | str, open_enum_validator(ReportLevelReportOverride)
]
