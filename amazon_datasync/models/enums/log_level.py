from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevel(str, Enum):
    """Specifies the type of logs that DataSync publishes to a Amazon CloudWatch Logs log group. To specify the log
    group, see CloudWatchLogGroupArn. BASIC - Publishes logs with only basic information (such as transfer errors).
    TRANSFER - Publishes logs for all files or objects that your DataSync task transfers and performs data-integrity
    checks on. OFF - No logs are published."""

    OFF = "OFF"
    BASIC = "BASIC"
    TRANSFER = "TRANSFER"

    __str__ = str.__str__


LogLevelOrStr: TypeAlias = Annotated[LogLevel | str, open_enum_validator(LogLevel)]
