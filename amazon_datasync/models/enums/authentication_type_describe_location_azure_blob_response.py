from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationTypeDescribeLocationAzureBlobResponse(str, Enum):
    """The authentication method DataSync uses to access your Azure Blob Storage. DataSync can access blob storage using
    a shared access signature (SAS) or an OpenID Connect (OIDC) token."""

    SAS = "SAS"
    NONE = "NONE"
    OIDC = "OIDC"

    __str__ = str.__str__


AuthenticationTypeDescribeLocationAzureBlobResponseOrStr: TypeAlias = Annotated[
    AuthenticationTypeDescribeLocationAzureBlobResponse | str,
    open_enum_validator(AuthenticationTypeDescribeLocationAzureBlobResponse),
]
