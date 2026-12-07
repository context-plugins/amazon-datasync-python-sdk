from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReportLevelTaskReportConfig(str, Enum):
    """Specifies whether you want your task report to include only what went wrong with your transfer or a list of what
    succeeded and didn't. ERRORS_ONLY: A report shows what DataSync was unable to transfer, skip, verify, and delete.
    SUCCESSES_AND_ERRORS: A report shows what DataSync was able and unable to transfer, skip, verify, and delete."""

    ERRORS_ONLY = "ERRORS_ONLY"
    SUCCESSES_AND_ERRORS = "SUCCESSES_AND_ERRORS"

    __str__ = str.__str__


ReportLevelTaskReportConfigOrStr: TypeAlias = Annotated[
    ReportLevelTaskReportConfig | str, open_enum_validator(ReportLevelTaskReportConfig)
]
