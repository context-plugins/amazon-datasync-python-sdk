from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Version(str, Enum):
    """Specifies the NFS version that you want DataSync to use when mounting your NFS share. If the server refuses to
    use the version specified, the task fails. You can specify the following options: AUTOMATIC (default): DataSync
    chooses NFS version 4.1. For Amazon FSx for OpenZFS locations, DataSync first attempts to use NFS version 4.2, then
    falls back to version 4.1, and then to earlier versions if needed. NFS3: Stateless protocol version that allows for
    asynchronous writes on the server. NFSv4_0: Stateful, firewall-friendly protocol version that supports delegations
    and pseudo file systems. NFSv4"""

    AUTOMATIC = "AUTOMATIC"
    NFS3 = "NFS3"
    NFS4_0 = "NFS4_0"
    NFS4_1 = "NFS4_1"
    NFS4_2 = "NFS4_2"

    __str__ = str.__str__


VersionOrStr: TypeAlias = Annotated[Version | str, open_enum_validator(Version)]
