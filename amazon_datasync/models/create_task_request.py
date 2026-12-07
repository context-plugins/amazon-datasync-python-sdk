from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.task_mode import TaskModeOrStr
from .filter_rule import FilterRule, FilterRuleDict
from .manifest_config import ManifestConfig, ManifestConfigDict
from .options import Options, OptionsDict
from .tag_list_entry import TagListEntry, TagListEntryDict
from .task_report_config import TaskReportConfig, TaskReportConfigDict
from .task_schedule import TaskSchedule, TaskScheduleDict


class CreateTaskRequest(SdkBaseModel):
    source_location_arn: str = Field(alias="SourceLocationArn")
    """Specifies the ARN of your transfer's source location."""

    destination_location_arn: str = Field(alias="DestinationLocationArn")
    """Specifies the ARN of your transfer's destination location."""

    cloud_watch_log_group_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogGroupArn")
    """Specifies the Amazon Resource Name (ARN) of an Amazon CloudWatch log group for monitoring your task. For Enhanced
    mode tasks, you don't need to specify anything. DataSync automatically sends logs to a CloudWatch log group named
    /aws/datasync."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Specifies the name of your task."""

    options: Optional[Options] = Field(default=UNSET, alias="Options")
    excludes: Optional[list[FilterRule]] = Field(default=UNSET, alias="Excludes")
    """Specifies exclude filters that define the files, objects, and folders in your source location that you don't want
    DataSync to transfer. For more information and examples, see Specifying what DataSync transfers by using filters."""

    schedule: Optional[TaskSchedule] = Field(default=UNSET, alias="Schedule")
    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """Specifies the tags that you want to apply to your task. Tags are key-value pairs that help you manage, filter,
    and search for your DataSync resources."""

    includes: Optional[list[FilterRule]] = Field(default=UNSET, alias="Includes")
    """Specifies include filters that define the files, objects, and folders in your source location that you want
    DataSync to transfer. For more information and examples, see Specifying what DataSync transfers by using filters."""

    manifest_config: Optional[ManifestConfig] = Field(default=UNSET, alias="ManifestConfig")
    task_report_config: Optional[TaskReportConfig] = Field(default=UNSET, alias="TaskReportConfig")
    task_mode: Optional[TaskModeOrStr] = Field(default=UNSET, alias="TaskMode")
    """Specifies one of the following task modes for your data transfer: ENHANCED - Transfer virtually unlimited numbers
    of objects with higher performance than Basic mode. Enhanced mode tasks optimize the data transfer process by
    listing, preparing, transferring, and verifying data in parallel. Enhanced mode is currently available for all
    transfers except those that use Amazon S3 on Outposts. To create an Enhanced mode task, the IAM role that you use to
    call the CreateTask operation must have the iam:CreateServiceLinkedRole permission. BASIC (default) - Transfer files
    or objects between Amazon Web S"""


class CreateTaskRequestDict(TypedDict):
    source_location_arn: str
    destination_location_arn: str
    cloud_watch_log_group_arn: NotRequired[str]
    name: NotRequired[str]
    options: NotRequired[OptionsDict]
    excludes: NotRequired[list[FilterRuleDict]]
    schedule: NotRequired[TaskScheduleDict]
    tags: NotRequired[list[TagListEntryDict]]
    includes: NotRequired[list[FilterRuleDict]]
    manifest_config: NotRequired[ManifestConfigDict]
    task_report_config: NotRequired[TaskReportConfigDict]
    task_mode: NotRequired[TaskModeOrStr]
