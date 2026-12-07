from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_rule import FilterRule, FilterRuleDict
from .manifest_config import ManifestConfig, ManifestConfigDict
from .options import Options, OptionsDict
from .task_report_config_aws_data_sync_operations_api import (
    TaskReportConfigAwsDataSyncOperationsApi,
    TaskReportConfigAwsDataSyncOperationsApiDict,
)
from .task_schedule import TaskSchedule, TaskScheduleDict


class UpdateTaskRequest(SdkBaseModel):
    task_arn: str = Field(alias="TaskArn")
    """Specifies the ARN of the task that you want to update."""

    options: Optional[Options] = Field(default=UNSET, alias="Options")
    excludes: Optional[list[FilterRule]] = Field(default=UNSET, alias="Excludes")
    """Specifies exclude filters that define the files, objects, and folders in your source location that you don't want
    DataSync to transfer. For more information and examples, see Specifying what DataSync transfers by using filters."""

    schedule: Optional[TaskSchedule] = Field(default=UNSET, alias="Schedule")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Specifies the name of your task."""

    cloud_watch_log_group_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogGroupArn")
    """Specifies the Amazon Resource Name (ARN) of an Amazon CloudWatch log group for monitoring your task. For Enhanced
    mode tasks, you must use /aws/datasync as your log group name. For example:
    arn:aws:logs:us-east-1:111222333444:log-group:/aws/datasync:* For more information, see Monitoring data transfers
    with CloudWatch Logs."""

    includes: Optional[list[FilterRule]] = Field(default=UNSET, alias="Includes")
    """Specifies include filters define the files, objects, and folders in your source location that you want DataSync
    to transfer. For more information and examples, see Specifying what DataSync transfers by using filters."""

    manifest_config: Optional[ManifestConfig] = Field(default=UNSET, alias="ManifestConfig")
    task_report_config: Optional[TaskReportConfigAwsDataSyncOperationsApi] = Field(
        default=UNSET, alias="TaskReportConfig"
    )


class UpdateTaskRequestDict(TypedDict):
    task_arn: str
    options: NotRequired[OptionsDict]
    excludes: NotRequired[list[FilterRuleDict]]
    schedule: NotRequired[TaskScheduleDict]
    name: NotRequired[str]
    cloud_watch_log_group_arn: NotRequired[str]
    includes: NotRequired[list[FilterRuleDict]]
    manifest_config: NotRequired[ManifestConfigDict]
    task_report_config: NotRequired[TaskReportConfigAwsDataSyncOperationsApiDict]
