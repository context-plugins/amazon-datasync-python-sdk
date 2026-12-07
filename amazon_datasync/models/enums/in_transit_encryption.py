from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InTransitEncryption(str, Enum):
    """Specifies whether you want DataSync to use Transport Layer Security (TLS) 1.2 encryption when it transfers data
    to or from your Amazon EFS file system. If you specify an access point using AccessPointArn or an IAM role using
    FileSystemAccessRoleArn, you must set this parameter to TLS1_2."""

    NONE = "NONE"
    TLS1_2 = "TLS1_2"

    __str__ = str.__str__


InTransitEncryptionOrStr: TypeAlias = Annotated[InTransitEncryption | str, open_enum_validator(InTransitEncryption)]
