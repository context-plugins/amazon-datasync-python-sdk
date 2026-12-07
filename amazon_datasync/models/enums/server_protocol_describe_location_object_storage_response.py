from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServerProtocolDescribeLocationObjectStorageResponse(str, Enum):
    """The protocol that your object storage system uses to communicate."""

    HTTPS = "HTTPS"
    HTTP = "HTTP"

    __str__ = str.__str__


ServerProtocolDescribeLocationObjectStorageResponseOrStr: TypeAlias = Annotated[
    ServerProtocolDescribeLocationObjectStorageResponse | str,
    open_enum_validator(ServerProtocolDescribeLocationObjectStorageResponse),
]
