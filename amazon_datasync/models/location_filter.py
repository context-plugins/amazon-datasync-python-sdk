from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.name_aws_data_sync_operations_api import NameAwsDataSyncOperationsApiOrStr
from .enums.operator import OperatorOrStr


class LocationFilter(SdkBaseModel):
    name: NameAwsDataSyncOperationsApiOrStr = Field(alias="Name")
    """The name of the filter being used. Each API call supports a list of filters that are available for it (for
    example, LocationType for ListLocations)."""

    values: list[str] = Field(alias="Values")
    """The values that you want to filter for. For example, you might want to display only Amazon S3 locations."""

    operator: OperatorOrStr = Field(alias="Operator")
    """The operator that is used to compare filter values (for example, Equals or Contains)."""


class LocationFilterDict(TypedDict):
    name: NameAwsDataSyncOperationsApiOrStr
    values: list[str]
    operator: OperatorOrStr
