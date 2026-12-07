from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransferStatus(str, Enum):
    """The status of the TRANSFERRING step for your task execution. For more information, see Task execution
    statuses."""

    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    __str__ = str.__str__


TransferStatusOrStr: TypeAlias = Annotated[TransferStatus | str, open_enum_validator(TransferStatus)]
