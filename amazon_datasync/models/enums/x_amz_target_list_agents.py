from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAgents(str, Enum):
    FMRS_SERVICE_LIST_AGENTS = "FmrsService.ListAgents"

    __str__ = str.__str__


XAmzTargetListAgentsOrStr: TypeAlias = Annotated[XAmzTargetListAgents | str, open_enum_validator(XAmzTargetListAgents)]
