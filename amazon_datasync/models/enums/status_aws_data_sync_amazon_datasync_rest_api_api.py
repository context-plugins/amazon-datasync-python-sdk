from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsDataSyncAmazonDatasyncRestApiApi(str, Enum):
    """Specifies whether to enable or disable your task schedule. Your schedule is enabled by default, but there can be
    situations where you need to disable it. For example, you might need to pause a recurring transfer to fix an issue
    with your task or perform maintenance on your storage system. DataSync might disable your schedule automatically if
    your task fails repeatedly with the same error. For more information, see TaskScheduleDetails."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusAwsDataSyncAmazonDatasyncRestApiApiOrStr: TypeAlias = Annotated[
    StatusAwsDataSyncAmazonDatasyncRestApiApi | str, open_enum_validator(StatusAwsDataSyncAmazonDatasyncRestApiApi)
]
