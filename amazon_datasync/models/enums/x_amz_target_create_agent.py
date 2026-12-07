from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateAgent(str, Enum):
    FMRS_SERVICE_CREATE_AGENT = "FmrsService.CreateAgent"

    __str__ = str.__str__


XAmzTargetCreateAgentOrStr: TypeAlias = Annotated[
    XAmzTargetCreateAgent | str, open_enum_validator(XAmzTargetCreateAgent)
]
