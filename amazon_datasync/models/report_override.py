from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.report_level_report_override import ReportLevelReportOverrideOrStr


class ReportOverride(SdkBaseModel):
    report_level: Optional[ReportLevelReportOverrideOrStr] = Field(default=UNSET, alias="ReportLevel")
    """Specifies whether your task report includes errors only or successes and errors. For example, your report might
    mostly include only what didn't go well in your transfer (ERRORS_ONLY). At the same time, you want to verify that
    your task filter is working correctly. In this situation, you can get a list of what files DataSync successfully
    skipped and if something transferred that you didn't to transfer (SUCCESSES_AND_ERRORS)."""


class ReportOverrideDict(TypedDict):
    report_level: NotRequired[ReportLevelReportOverrideOrStr]
