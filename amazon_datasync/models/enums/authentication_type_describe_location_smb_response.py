from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationTypeDescribeLocationSmbResponse(str, Enum):
    """The authentication protocol that DataSync uses to connect to your SMB file server."""

    NTLM = "NTLM"
    KERBEROS = "KERBEROS"

    __str__ = str.__str__


AuthenticationTypeDescribeLocationSmbResponseOrStr: TypeAlias = Annotated[
    AuthenticationTypeDescribeLocationSmbResponse | str,
    open_enum_validator(AuthenticationTypeDescribeLocationSmbResponse),
]
