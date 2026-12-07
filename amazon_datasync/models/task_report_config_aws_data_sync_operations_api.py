from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.object_version_ids import ObjectVersionIdsOrStr
from .enums.output_type import OutputTypeOrStr
from .enums.report_level_task_report_config import ReportLevelTaskReportConfigOrStr
from .report_destination import ReportDestination, ReportDestinationDict
from .report_overrides import ReportOverrides, ReportOverridesDict


class TaskReportConfigAwsDataSyncOperationsApi(SdkBaseModel):
    destination: Optional[ReportDestination] = Field(default=UNSET, alias="Destination")
    output_type: Optional[OutputTypeOrStr] = Field(default=UNSET, alias="OutputType")
    """Specifies the type of task report that you want: SUMMARY_ONLY: Provides necessary details about your task,
    including the number of files, objects, and directories transferred and transfer duration. STANDARD: Provides
    complete details about your task, including a full list of files, objects, and directories that were transferred,
    skipped, verified, and more."""

    report_level: Optional[ReportLevelTaskReportConfigOrStr] = Field(default=UNSET, alias="ReportLevel")
    """Specifies whether you want your task report to include only what went wrong with your transfer or a list of what
    succeeded and didn't. ERRORS_ONLY: A report shows what DataSync was unable to transfer, skip, verify, and delete.
    SUCCESSES_AND_ERRORS: A report shows what DataSync was able and unable to transfer, skip, verify, and delete."""

    object_version_ids: Optional[ObjectVersionIdsOrStr] = Field(default=UNSET, alias="ObjectVersionIds")
    """Specifies whether your task report includes the new version of each object transferred into an S3 bucket. This
    only applies if you enable versioning on your bucket. Keep in mind that setting this to INCLUDE can increase the
    duration of your task execution."""

    overrides: Optional[ReportOverrides] = Field(default=UNSET, alias="Overrides")


class TaskReportConfigAwsDataSyncOperationsApiDict(TypedDict):
    destination: NotRequired[ReportDestinationDict]
    output_type: NotRequired[OutputTypeOrStr]
    report_level: NotRequired[ReportLevelTaskReportConfigOrStr]
    object_version_ids: NotRequired[ObjectVersionIdsOrStr]
    overrides: NotRequired[ReportOverridesDict]
