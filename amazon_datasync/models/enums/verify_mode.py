from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VerifyMode(str, Enum):
    """Specifies if and how DataSync checks the integrity of your data at the end of your transfer.
    ONLY_FILES_TRANSFERRED (recommended) - DataSync calculates the checksum of transferred data (including metadata) at
    the source location. At the end of the transfer, DataSync then compares this checksum to the checksum calculated on
    that data at the destination. This is the default option for Enhanced mode tasks. We recommend this option when
    transferring to S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive storage classes. For more information, see
    Storage class considerations with Amazon S3 loc"""

    POINT_IN_TIME_CONSISTENT = "POINT_IN_TIME_CONSISTENT"
    ONLY_FILES_TRANSFERRED = "ONLY_FILES_TRANSFERRED"
    NONE = "NONE"

    __str__ = str.__str__


VerifyModeOrStr: TypeAlias = Annotated[VerifyMode | str, open_enum_validator(VerifyMode)]
