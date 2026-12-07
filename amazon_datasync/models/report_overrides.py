from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report_override import ReportOverride, ReportOverrideDict


class ReportOverrides(SdkBaseModel):
    transferred: Optional[ReportOverride] = Field(default=UNSET, alias="Transferred")
    verified: Optional[ReportOverride] = Field(default=UNSET, alias="Verified")
    deleted: Optional[ReportOverride] = Field(default=UNSET, alias="Deleted")
    skipped: Optional[ReportOverride] = Field(default=UNSET, alias="Skipped")


class ReportOverridesDict(TypedDict):
    transferred: NotRequired[ReportOverrideDict]
    verified: NotRequired[ReportOverrideDict]
    deleted: NotRequired[ReportOverrideDict]
    skipped: NotRequired[ReportOverrideDict]
