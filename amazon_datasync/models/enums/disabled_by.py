from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DisabledBy(str, Enum):
    """Indicates how your task schedule was disabled. USER - Your schedule was manually disabled by using the UpdateTask
    operation or DataSync console. SERVICE - Your schedule was automatically disabled by DataSync because the task
    failed repeatedly with the same error."""

    USER = "USER"
    SERVICE = "SERVICE"

    __str__ = str.__str__


DisabledByOrStr: TypeAlias = Annotated[DisabledBy | str, open_enum_validator(DisabledBy)]
