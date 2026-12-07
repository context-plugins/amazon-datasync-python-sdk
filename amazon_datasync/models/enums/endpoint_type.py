from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointType(str, Enum):
    """The type of service endpoint that your agent is connected to."""

    PUBLIC = "PUBLIC"
    PRIVATE_LINK = "PRIVATE_LINK"
    FIPS = "FIPS"
    FIPS_PRIVATE_LINK = "FIPS_PRIVATE_LINK"

    __str__ = str.__str__


EndpointTypeOrStr: TypeAlias = Annotated[EndpointType | str, open_enum_validator(EndpointType)]
