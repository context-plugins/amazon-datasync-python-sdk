from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ObjectVersionIds(str, Enum):
    """Specifies whether your task report includes the new version of each object transferred into an S3 bucket. This
    only applies if you enable versioning on your bucket. Keep in mind that setting this to INCLUDE can increase the
    duration of your task execution."""

    INCLUDE = "INCLUDE"
    NONE = "NONE"

    __str__ = str.__str__


ObjectVersionIdsOrStr: TypeAlias = Annotated[ObjectVersionIds | str, open_enum_validator(ObjectVersionIds)]
