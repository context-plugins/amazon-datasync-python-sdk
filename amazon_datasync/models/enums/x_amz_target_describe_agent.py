from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAgent(str, Enum):
    FMRS_SERVICE_DESCRIBE_AGENT = "FmrsService.DescribeAgent"

    __str__ = str.__str__


XAmzTargetDescribeAgentOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAgent | str, open_enum_validator(XAmzTargetDescribeAgent)
]
