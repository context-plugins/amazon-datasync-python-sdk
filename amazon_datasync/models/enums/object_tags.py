from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ObjectTags(str, Enum):
    """Specifies whether you want DataSync to PRESERVE object tags (default behavior) when transferring between object
    storage systems. If you want your DataSync task to ignore object tags, specify the NONE value."""

    PRESERVE = "PRESERVE"
    NONE = "NONE"

    __str__ = str.__str__


ObjectTagsOrStr: TypeAlias = Annotated[ObjectTags | str, open_enum_validator(ObjectTags)]
