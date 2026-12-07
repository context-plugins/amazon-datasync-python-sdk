from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VerifyStatus(str, Enum):
    """The status of the VERIFYING step for your task execution. For more information, see Task execution statuses."""

    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    __str__ = str.__str__


VerifyStatusOrStr: TypeAlias = Annotated[VerifyStatus | str, open_enum_validator(VerifyStatus)]
