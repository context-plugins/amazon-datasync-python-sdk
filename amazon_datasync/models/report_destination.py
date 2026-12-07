from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report_destination_s3 import ReportDestinationS3, ReportDestinationS3Dict


class ReportDestination(SdkBaseModel):
    s3: Optional[ReportDestinationS3] = Field(default=UNSET, alias="S3")


class ReportDestinationDict(TypedDict):
    s3: NotRequired[ReportDestinationS3Dict]
