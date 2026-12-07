from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskMode(str, Enum):
    """Specifies one of the following task modes for your data transfer: ENHANCED - Transfer virtually unlimited numbers
    of objects with higher performance than Basic mode. Enhanced mode tasks optimize the data transfer process by
    listing, preparing, transferring, and verifying data in parallel. Enhanced mode is currently available for all
    transfers except those that use Amazon S3 on Outposts. To create an Enhanced mode task, the IAM role that you use to
    call the CreateTask operation must have the iam:CreateServiceLinkedRole permission. BASIC (default) - Transfer files
    or objects between Amazon Web S"""

    BASIC = "BASIC"
    ENHANCED = "ENHANCED"

    __str__ = str.__str__


TaskModeOrStr: TypeAlias = Annotated[TaskMode | str, open_enum_validator(TaskMode)]
