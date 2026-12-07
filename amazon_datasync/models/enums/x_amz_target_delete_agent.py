from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAgent(str, Enum):
    FMRS_SERVICE_DELETE_AGENT = "FmrsService.DeleteAgent"

    __str__ = str.__str__


XAmzTargetDeleteAgentOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAgent | str, open_enum_validator(XAmzTargetDeleteAgent)
]
