from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_rule import FilterRule, FilterRuleDict
from .manifest_config import ManifestConfig, ManifestConfigDict
from .options import Options, OptionsDict
from .tag_list_entry import TagListEntry, TagListEntryDict
from .task_report_config import TaskReportConfig, TaskReportConfigDict


class StartTaskExecutionRequest(SdkBaseModel):
    task_arn: str = Field(alias="TaskArn")
    """Specifies the Amazon Resource Name (ARN) of the task that you want to start."""

    override_options: Optional[Options] = Field(default=UNSET, alias="OverrideOptions")
    includes: Optional[list[FilterRule]] = Field(default=UNSET, alias="Includes")
    """Specifies a list of filter rules that determines which files to include when running a task. The pattern should
    contain a single filter string that consists of the patterns to include. The patterns are delimited by "|" (that is,
    a pipe), for example, "/folder1|/folder2"."""

    excludes: Optional[list[FilterRule]] = Field(default=UNSET, alias="Excludes")
    """Specifies a list of filter rules that determines which files to exclude from a task. The list contains a single
    filter string that consists of the patterns to exclude. The patterns are delimited by "|" (that is, a pipe), for
    example, "/folder1|/folder2"."""

    manifest_config: Optional[ManifestConfig] = Field(default=UNSET, alias="ManifestConfig")
    task_report_config: Optional[TaskReportConfig] = Field(default=UNSET, alias="TaskReportConfig")
    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """Specifies the tags that you want to apply to the Amazon Resource Name (ARN) representing the task execution. Tags
    are key-value pairs that help you manage, filter, and search for your DataSync resources."""


class StartTaskExecutionRequestDict(TypedDict):
    task_arn: str
    override_options: NotRequired[OptionsDict]
    includes: NotRequired[list[FilterRuleDict]]
    excludes: NotRequired[list[FilterRuleDict]]
    manifest_config: NotRequired[ManifestConfigDict]
    task_report_config: NotRequired[TaskReportConfigDict]
    tags: NotRequired[list[TagListEntryDict]]
