from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecurityDescriptorCopyFlags(str, Enum):
    """Specifies which components of the SMB security descriptor are copied from source to destination objects. This
    value is only used for transfers between SMB and Amazon FSx for Windows File Server locations or between two FSx for
    Windows File Server locations. For more information, see Understanding how DataSync handles file and object
    metadata. OWNER_DACL (default) - For each copied object, DataSync copies the following metadata: The object owner.
    NTFS discretionary access control lists (DACLs), which determine whether to grant access to an object. DataSync
    won't copy NTFS system access control"""

    NONE = "NONE"
    OWNER_DACL = "OWNER_DACL"
    OWNER_DACL_SACL = "OWNER_DACL_SACL"

    __str__ = str.__str__


SecurityDescriptorCopyFlagsOrStr: TypeAlias = Annotated[
    SecurityDescriptorCopyFlags | str, open_enum_validator(SecurityDescriptorCopyFlags)
]
