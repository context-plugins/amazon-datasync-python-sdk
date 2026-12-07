from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_describe_task_response import StatusDescribeTaskResponseOrStr
from .enums.task_mode_variant_xvirzk import TaskModeVariantXvirzkOrStr
from .filter_rule import FilterRule, FilterRuleDict
from .manifest_config import ManifestConfig, ManifestConfigDict
from .options import Options, OptionsDict
from .task_report_config import TaskReportConfig, TaskReportConfigDict
from .task_schedule import TaskSchedule, TaskScheduleDict
from .task_schedule_details import TaskScheduleDetails, TaskScheduleDetailsDict


class DescribeTaskResponse(SdkBaseModel):
    task_arn: Optional[str] = Field(default=UNSET, alias="TaskArn")
    """The ARN of your task."""

    status: Optional[StatusDescribeTaskResponseOrStr] = Field(default=UNSET, alias="Status")
    """The status of your task. For information about what each status means, see Task statuses."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of your task."""

    current_task_execution_arn: Optional[str] = Field(default=UNSET, alias="CurrentTaskExecutionArn")
    """The ARN of the most recent task execution."""

    source_location_arn: Optional[str] = Field(default=UNSET, alias="SourceLocationArn")
    """The ARN of your transfer's source location."""

    destination_location_arn: Optional[str] = Field(default=UNSET, alias="DestinationLocationArn")
    """The ARN of your transfer's destination location."""

    cloud_watch_log_group_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogGroupArn")
    """The Amazon Resource Name (ARN) of an Amazon CloudWatch log group for monitoring your task. For more information,
    see Monitoring data transfers with CloudWatch Logs."""

    source_network_interface_arns: Optional[list[str]] = Field(default=UNSET, alias="SourceNetworkInterfaceArns")
    """The ARNs of the network interfaces that DataSync created for your source location."""

    destination_network_interface_arns: Optional[list[str]] = Field(
        default=UNSET, alias="DestinationNetworkInterfaceArns"
    )
    """The ARNs of the network interfaces that DataSync created for your destination location."""

    options: Optional[Options] = Field(default=UNSET, alias="Options")
    excludes: Optional[list[FilterRule]] = Field(default=UNSET, alias="Excludes")
    """The exclude filters that define the files, objects, and folders in your source location that you don't want
    DataSync to transfer. For more information and examples, see Specifying what DataSync transfers by using filters."""

    schedule: Optional[TaskSchedule] = Field(default=UNSET, alias="Schedule")
    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """If there's an issue with your task, you can use the error code to help you troubleshoot the problem. For more
    information, see Troubleshooting issues with DataSync transfers."""

    error_detail: Optional[str] = Field(default=UNSET, alias="ErrorDetail")
    """If there's an issue with your task, you can use the error details to help you troubleshoot the problem. For more
    information, see Troubleshooting issues with DataSync transfers."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that the task was created."""

    includes: Optional[list[FilterRule]] = Field(default=UNSET, alias="Includes")
    """The include filters that define the files, objects, and folders in your source location that you want DataSync to
    transfer. For more information and examples, see Specifying what DataSync transfers by using filters."""

    manifest_config: Optional[ManifestConfig] = Field(default=UNSET, alias="ManifestConfig")
    task_report_config: Optional[TaskReportConfig] = Field(default=UNSET, alias="TaskReportConfig")
    schedule_details: Optional[TaskScheduleDetails] = Field(default=UNSET, alias="ScheduleDetails")
    task_mode: Optional[TaskModeVariantXvirzkOrStr] = Field(default=UNSET, alias="TaskMode")
    """The task mode that you're using. For more information, see Choosing a task mode for your data transfer."""


class DescribeTaskResponseDict(TypedDict):
    task_arn: NotRequired[str]
    status: NotRequired[StatusDescribeTaskResponseOrStr]
    name: NotRequired[str]
    current_task_execution_arn: NotRequired[str]
    source_location_arn: NotRequired[str]
    destination_location_arn: NotRequired[str]
    cloud_watch_log_group_arn: NotRequired[str]
    source_network_interface_arns: NotRequired[list[str]]
    destination_network_interface_arns: NotRequired[list[str]]
    options: NotRequired[OptionsDict]
    excludes: NotRequired[list[FilterRuleDict]]
    schedule: NotRequired[TaskScheduleDict]
    error_code: NotRequired[str]
    error_detail: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    includes: NotRequired[list[FilterRuleDict]]
    manifest_config: NotRequired[ManifestConfigDict]
    task_report_config: NotRequired[TaskReportConfigDict]
    schedule_details: NotRequired[TaskScheduleDetailsDict]
    task_mode: NotRequired[TaskModeVariantXvirzkOrStr]
