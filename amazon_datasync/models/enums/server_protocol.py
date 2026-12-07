from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServerProtocol(str, Enum):
    """Specifies the protocol that your object storage server uses to communicate. If not specified, the default value
    is HTTPS."""

    HTTPS = "HTTPS"
    HTTP = "HTTP"

    __str__ = str.__str__


ServerProtocolOrStr: TypeAlias = Annotated[ServerProtocol | str, open_enum_validator(ServerProtocol)]
