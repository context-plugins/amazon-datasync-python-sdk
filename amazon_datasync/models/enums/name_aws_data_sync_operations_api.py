from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAwsDataSyncOperationsApi(str, Enum):
    """The name of the filter being used. Each API call supports a list of filters that are available for it (for
    example, LocationType for ListLocations)."""

    LOCATION_URI = "LocationUri"
    LOCATION_TYPE = "LocationType"
    CREATION_TIME = "CreationTime"

    __str__ = str.__str__


NameAwsDataSyncOperationsApiOrStr: TypeAlias = Annotated[
    NameAwsDataSyncOperationsApi | str, open_enum_validator(NameAwsDataSyncOperationsApi)
]
