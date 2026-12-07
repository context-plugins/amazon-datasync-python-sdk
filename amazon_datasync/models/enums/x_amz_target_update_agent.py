from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAgent(str, Enum):
    FMRS_SERVICE_UPDATE_AGENT = "FmrsService.UpdateAgent"

    __str__ = str.__str__


XAmzTargetUpdateAgentOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAgent | str, open_enum_validator(XAmzTargetUpdateAgent)
]
