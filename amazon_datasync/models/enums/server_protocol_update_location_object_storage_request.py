from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServerProtocolUpdateLocationObjectStorageRequest(str, Enum):
    """Specifies the protocol that your object storage server uses to communicate."""

    HTTPS = "HTTPS"
    HTTP = "HTTP"

    __str__ = str.__str__


ServerProtocolUpdateLocationObjectStorageRequestOrStr: TypeAlias = Annotated[
    ServerProtocolUpdateLocationObjectStorageRequest | str,
    open_enum_validator(ServerProtocolUpdateLocationObjectStorageRequest),
]
