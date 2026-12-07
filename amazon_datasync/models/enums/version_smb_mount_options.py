from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VersionSmbMountOptions(str, Enum):
    """By default, DataSync automatically chooses an SMB protocol version based on negotiation with your SMB file
    server. You also can configure DataSync to use a specific SMB version, but we recommend doing this only if DataSync
    has trouble negotiating with the SMB file server automatically. These are the following options for configuring the
    SMB version: AUTOMATIC (default): DataSync and the SMB file server negotiate the highest version of SMB that they
    mutually support between 2.1 and 3.1.1. This is the recommended option. If you instead choose a specific version
    that your file server doesn't supp"""

    AUTOMATIC = "AUTOMATIC"
    SMB2 = "SMB2"
    SMB3 = "SMB3"
    SMB1 = "SMB1"
    SMB2_0 = "SMB2_0"

    __str__ = str.__str__


VersionSmbMountOptionsOrStr: TypeAlias = Annotated[
    VersionSmbMountOptions | str, open_enum_validator(VersionSmbMountOptions)
]
