from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ObjectMetadata(str, Enum):
    """Specifies whether you want DataSync to PRESERVE object metadata (default behavior) when transferring between
    object storage systems. If you want your DataSync task to ignore object metadata, specify the NONE value. Even if
    you specify NONE, metadata for the last modified time is still preserved."""

    PRESERVE = "PRESERVE"
    NONE = "NONE"

    __str__ = str.__str__


ObjectMetadataOrStr: TypeAlias = Annotated[ObjectMetadata | str, open_enum_validator(ObjectMetadata)]
