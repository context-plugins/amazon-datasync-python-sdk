from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskModeVariantXvirzk(str, Enum):
    """The task mode that you're using. For more information, see Choosing a task mode for your data transfer."""

    BASIC = "BASIC"
    ENHANCED = "ENHANCED"

    __str__ = str.__str__


TaskModeVariantXvirzkOrStr: TypeAlias = Annotated[
    TaskModeVariantXvirzk | str, open_enum_validator(TaskModeVariantXvirzk)
]
