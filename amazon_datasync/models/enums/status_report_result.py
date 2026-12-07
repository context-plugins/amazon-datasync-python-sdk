from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReportResult(str, Enum):
    """Indicates whether DataSync is still working on your report, created a report, or can't create a complete
    report."""

    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusReportResultOrStr: TypeAlias = Annotated[StatusReportResult | str, open_enum_validator(StatusReportResult)]
