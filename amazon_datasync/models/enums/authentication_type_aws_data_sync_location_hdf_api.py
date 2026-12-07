from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationTypeAwsDataSyncLocationHdfApi(str, Enum):
    """The type of authentication used to determine the identity of the user."""

    SIMPLE = "SIMPLE"
    KERBEROS = "KERBEROS"

    __str__ = str.__str__


AuthenticationTypeAwsDataSyncLocationHdfApiOrStr: TypeAlias = Annotated[
    AuthenticationTypeAwsDataSyncLocationHdfApi | str, open_enum_validator(AuthenticationTypeAwsDataSyncLocationHdfApi)
]
