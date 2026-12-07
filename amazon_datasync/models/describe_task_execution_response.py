from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_data_sync_task_execution_api import StatusAwsDataSyncTaskExecutionApiOrStr
from .enums.task_mode_variant_xvirzk import TaskModeVariantXvirzkOrStr
from .filter_rule import FilterRule, FilterRuleDict
from .manifest_config import ManifestConfig, ManifestConfigDict
from .options import Options, OptionsDict
from .report_result import ReportResult, ReportResultDict
from .task_execution_files_failed_detail import TaskExecutionFilesFailedDetail, TaskExecutionFilesFailedDetailDict
from .task_execution_files_listed_detail import TaskExecutionFilesListedDetail, TaskExecutionFilesListedDetailDict
from .task_execution_folders_failed_detail import TaskExecutionFoldersFailedDetail, TaskExecutionFoldersFailedDetailDict
from .task_execution_folders_listed_detail import TaskExecutionFoldersListedDetail, TaskExecutionFoldersListedDetailDict
from .task_execution_result_detail import TaskExecutionResultDetail, TaskExecutionResultDetailDict
from .task_report_config import TaskReportConfig, TaskReportConfigDict


class DescribeTaskExecutionResponse(SdkBaseModel):
    task_execution_arn: Optional[str] = Field(default=UNSET, alias="TaskExecutionArn")
    """The ARN of the task execution that you wanted information about. TaskExecutionArn is hierarchical and includes
    TaskArn for the task that was executed. For example, a TaskExecution value with the ARN
    arn:aws:datasync:us-east-1:111222333444:task/task-0208075f79cedf4a2/execution/exec-08ef1e88ec491019b executed the
    task with the ARN arn:aws:datasync:us-east-1:111222333444:task/task-0208075f79cedf4a2."""

    status: Optional[StatusAwsDataSyncTaskExecutionApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the task execution."""

    options: Optional[Options] = Field(default=UNSET, alias="Options")
    excludes: Optional[list[FilterRule]] = Field(default=UNSET, alias="Excludes")
    """A list of filter rules that exclude specific data during your transfer. For more information and examples, see
    Filtering data transferred by DataSync."""

    includes: Optional[list[FilterRule]] = Field(default=UNSET, alias="Includes")
    """A list of filter rules that include specific data during your transfer. For more information and examples, see
    Filtering data transferred by DataSync."""

    manifest_config: Optional[ManifestConfig] = Field(default=UNSET, alias="ManifestConfig")
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time that DataSync sends the request to start the task execution. For non-queued tasks, LaunchTime and
    StartTime are typically the same. For queued tasks, LaunchTime is typically later than StartTime because previously
    queued tasks must finish running before newer tasks can begin."""

    estimated_files_to_transfer: Optional[int] = Field(default=UNSET, alias="EstimatedFilesToTransfer")
    """The number of files, objects, and directories that DataSync expects to transfer over the network. This value is
    calculated while DataSync prepares the transfer. How this gets calculated depends primarily on your task’s transfer
    mode configuration: If TranserMode is set to CHANGED - The calculation is based on comparing the content of the
    source and destination locations and determining the difference that needs to be transferred. The difference can
    include: Anything that's added or modified at the source location. Anything that's in both locations and modified at
    the destination after an initi"""

    estimated_bytes_to_transfer: Optional[int] = Field(default=UNSET, alias="EstimatedBytesToTransfer")
    """The number of logical bytes that DataSync expects to write to the destination location."""

    files_transferred: Optional[int] = Field(default=UNSET, alias="FilesTransferred")
    """The number of files, objects, and directories that DataSync actually transfers over the network. This value is
    updated periodically during your task execution when something is read from the source and sent over the network. If
    DataSync fails to transfer something, this value can be less than EstimatedFilesToTransfer. In some cases, this
    value can also be greater than EstimatedFilesToTransfer. This element is implementation-specific for some location
    types, so don't use it as an exact indication of what's transferring or to monitor your task execution. For Enhanced
    mode tasks, this counter onl"""

    bytes_written: Optional[int] = Field(default=UNSET, alias="BytesWritten")
    """The number of logical bytes that DataSync actually writes to the destination location."""

    bytes_transferred: Optional[int] = Field(default=UNSET, alias="BytesTransferred")
    """The number of bytes that DataSync sends to the network before compression (if compression is possible). For the
    number of bytes transferred over the network, see BytesCompressed."""

    bytes_compressed: Optional[int] = Field(default=UNSET, alias="BytesCompressed")
    """The number of physical bytes that DataSync transfers over the network after compression (if compression is
    possible). This number is typically less than BytesTransferred unless the data isn't compressible."""

    result: Optional[TaskExecutionResultDetail] = Field(default=UNSET, alias="Result")
    task_report_config: Optional[TaskReportConfig] = Field(default=UNSET, alias="TaskReportConfig")
    files_deleted: Optional[int] = Field(default=UNSET, alias="FilesDeleted")
    """The number of files, objects, and directories that DataSync actually deletes in your destination location. If you
    don't configure your task to delete data in the destination that isn't in the source, the value is always 0. For
    Enhanced mode tasks, this counter only includes files or objects. Directories are counted in FoldersDeleted."""

    files_skipped: Optional[int] = Field(default=UNSET, alias="FilesSkipped")
    """The number of files, objects, and directories that DataSync skips during your transfer. For Enhanced mode tasks,
    this counter only includes files or objects. Directories are counted in FoldersSkipped."""

    files_verified: Optional[int] = Field(default=UNSET, alias="FilesVerified")
    """The number of files, objects, and directories that DataSync verifies during your transfer. When you configure
    your task to verify only the data that's transferred, DataSync doesn't verify directories in some situations or
    files that fail to transfer. For Enhanced mode tasks, this counter only includes files or objects. Directories are
    counted in FoldersVerified."""

    report_result: Optional[ReportResult] = Field(default=UNSET, alias="ReportResult")
    estimated_files_to_delete: Optional[int] = Field(default=UNSET, alias="EstimatedFilesToDelete")
    """The number of files, objects, and directories that DataSync expects to delete in your destination location. If
    you don't configure your task to delete data in the destination that isn't in the source, the value is always 0. For
    Enhanced mode tasks, this counter only includes files or objects. Directories are counted in
    EstimatedFoldersToDelete."""

    task_mode: Optional[TaskModeVariantXvirzkOrStr] = Field(default=UNSET, alias="TaskMode")
    """The task mode that you're using. For more information, see Choosing a task mode for your data transfer."""

    files_prepared: Optional[int] = Field(default=UNSET, alias="FilesPrepared")
    """The number of files or objects that DataSync will attempt to transfer after comparing your source and destination
    locations. Applies only to Enhanced mode tasks. This counter isn't applicable if you configure your task to transfer
    all data. In that scenario, DataSync copies everything from the source to the destination without comparing
    differences between the locations."""

    files_listed: Optional[TaskExecutionFilesListedDetail] = Field(default=UNSET, alias="FilesListed")
    files_failed: Optional[TaskExecutionFilesFailedDetail] = Field(default=UNSET, alias="FilesFailed")
    estimated_folders_to_delete: Optional[int] = Field(default=UNSET, alias="EstimatedFoldersToDelete")
    """The number of directories that DataSync expects to delete in your destination location. If you don't configure
    your task to delete data in the destination that isn't in the source, the value is always 0. Applies only to
    Enhanced mode tasks."""

    estimated_folders_to_transfer: Optional[int] = Field(default=UNSET, alias="EstimatedFoldersToTransfer")
    """The number of directories that DataSync expects to transfer over the network. This value is calculated as
    DataSync prepares directories to transfer. How this gets calculated depends primarily on your task’s transfer mode
    configuration: If TranserMode is set to CHANGED - The calculation is based on comparing the content of the source
    and destination locations and determining the difference that needs to be transferred. The difference can include:
    Anything that's added or modified at the source location. Anything that's in both locations and modified at the
    destination after an initial transfer"""

    folders_skipped: Optional[int] = Field(default=UNSET, alias="FoldersSkipped")
    """The number of directories that DataSync skips during your transfer. Applies only to Enhanced mode tasks."""

    folders_prepared: Optional[int] = Field(default=UNSET, alias="FoldersPrepared")
    """The number of directories that DataSync will attempt to transfer after comparing your source and destination
    locations. Applies only to Enhanced mode tasks. This counter isn't applicable if you configure your task to transfer
    all data. In that scenario, DataSync copies everything from the source to the destination without comparing
    differences between the locations."""

    folders_transferred: Optional[int] = Field(default=UNSET, alias="FoldersTransferred")
    """The number of directories that DataSync actually transfers over the network. This value is updated periodically
    during your task execution when something is read from the source and sent over the network. If DataSync fails to
    transfer something, this value can be less than EstimatedFoldersToTransfer. In some cases, this value can also be
    greater than EstimatedFoldersToTransfer. Applies only to Enhanced mode tasks."""

    folders_verified: Optional[int] = Field(default=UNSET, alias="FoldersVerified")
    """The number of directories that DataSync verifies during your transfer. Applies only to Enhanced mode tasks."""

    folders_deleted: Optional[int] = Field(default=UNSET, alias="FoldersDeleted")
    """The number of directories that DataSync actually deletes in your destination location. If you don't configure
    your task to delete data in the destination that isn't in the source, the value is always 0. Applies only to
    Enhanced mode tasks."""

    folders_listed: Optional[TaskExecutionFoldersListedDetail] = Field(default=UNSET, alias="FoldersListed")
    folders_failed: Optional[TaskExecutionFoldersFailedDetail] = Field(default=UNSET, alias="FoldersFailed")
    launch_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LaunchTime")
    """The time that the task execution actually begins. For non-queued tasks, LaunchTime and StartTime are typically
    the same. For queued tasks, LaunchTime is typically later than StartTime because previously queued tasks must finish
    running before newer tasks can begin."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time that the transfer task ends."""


class DescribeTaskExecutionResponseDict(TypedDict):
    task_execution_arn: NotRequired[str]
    status: NotRequired[StatusAwsDataSyncTaskExecutionApiOrStr]
    options: NotRequired[OptionsDict]
    excludes: NotRequired[list[FilterRuleDict]]
    includes: NotRequired[list[FilterRuleDict]]
    manifest_config: NotRequired[ManifestConfigDict]
    start_time: NotRequired[RFC3339DateTime]
    estimated_files_to_transfer: NotRequired[int]
    estimated_bytes_to_transfer: NotRequired[int]
    files_transferred: NotRequired[int]
    bytes_written: NotRequired[int]
    bytes_transferred: NotRequired[int]
    bytes_compressed: NotRequired[int]
    result: NotRequired[TaskExecutionResultDetailDict]
    task_report_config: NotRequired[TaskReportConfigDict]
    files_deleted: NotRequired[int]
    files_skipped: NotRequired[int]
    files_verified: NotRequired[int]
    report_result: NotRequired[ReportResultDict]
    estimated_files_to_delete: NotRequired[int]
    task_mode: NotRequired[TaskModeVariantXvirzkOrStr]
    files_prepared: NotRequired[int]
    files_listed: NotRequired[TaskExecutionFilesListedDetailDict]
    files_failed: NotRequired[TaskExecutionFilesFailedDetailDict]
    estimated_folders_to_delete: NotRequired[int]
    estimated_folders_to_transfer: NotRequired[int]
    folders_skipped: NotRequired[int]
    folders_prepared: NotRequired[int]
    folders_transferred: NotRequired[int]
    folders_verified: NotRequired[int]
    folders_deleted: NotRequired[int]
    folders_listed: NotRequired[TaskExecutionFoldersListedDetailDict]
    folders_failed: NotRequired[TaskExecutionFoldersFailedDetailDict]
    launch_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
