from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationTypeAwsDataSyncLocationSmbApi(str, Enum):
    """Specifies the authentication protocol that DataSync uses to connect to your SMB file server. DataSync supports
    NTLM (default) and KERBEROS authentication. For more information, see Providing DataSync access to SMB file
    servers."""

    NTLM = "NTLM"
    KERBEROS = "KERBEROS"

    __str__ = str.__str__


AuthenticationTypeAwsDataSyncLocationSmbApiOrStr: TypeAlias = Annotated[
    AuthenticationTypeAwsDataSyncLocationSmbApi | str, open_enum_validator(AuthenticationTypeAwsDataSyncLocationSmbApi)
]
