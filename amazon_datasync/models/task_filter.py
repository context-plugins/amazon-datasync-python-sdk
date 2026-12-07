from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.name import NameOrStr
from .enums.operator import OperatorOrStr


class TaskFilter(SdkBaseModel):
    name: NameOrStr = Field(alias="Name")
    """The name of the filter being used. Each API call supports a list of filters that are available for it. For
    example, LocationId for ListTasks."""

    values: list[str] = Field(alias="Values")
    """The values that you want to filter for. For example, you might want to display only tasks for a specific
    destination location."""

    operator: OperatorOrStr = Field(alias="Operator")
    """The operator that is used to compare filter values (for example, Equals or Contains)."""


class TaskFilterDict(TypedDict):
    name: NameOrStr
    values: list[str]
    operator: OperatorOrStr
