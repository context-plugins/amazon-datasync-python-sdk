from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_report_result import StatusReportResultOrStr


class ReportResult(SdkBaseModel):
    status: Optional[StatusReportResultOrStr] = Field(default=UNSET, alias="Status")
    """Indicates whether DataSync is still working on your report, created a report, or can't create a complete
    report."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """Indicates the code associated with the error if DataSync can't create a complete report."""

    error_detail: Optional[str] = Field(default=UNSET, alias="ErrorDetail")
    """Provides details about issues creating a report."""


class ReportResultDict(TypedDict):
    status: NotRequired[StatusReportResultOrStr]
    error_code: NotRequired[str]
    error_detail: NotRequired[str]
