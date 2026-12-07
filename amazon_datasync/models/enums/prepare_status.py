from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrepareStatus(str, Enum):
    """The status of the PREPARING step for your task execution. For more information, see Task execution statuses."""

    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    __str__ = str.__str__


PrepareStatusOrStr: TypeAlias = Annotated[PrepareStatus | str, open_enum_validator(PrepareStatus)]
