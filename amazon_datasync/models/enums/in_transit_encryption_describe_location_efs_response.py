from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InTransitEncryptionDescribeLocationEfsResponse(str, Enum):
    """Indicates whether DataSync uses Transport Layer Security (TLS) encryption when transferring data to or from the
    Amazon EFS file system."""

    NONE = "NONE"
    TLS1_2 = "TLS1_2"

    __str__ = str.__str__


InTransitEncryptionDescribeLocationEfsResponseOrStr: TypeAlias = Annotated[
    InTransitEncryptionDescribeLocationEfsResponse | str,
    open_enum_validator(InTransitEncryptionDescribeLocationEfsResponse),
]
