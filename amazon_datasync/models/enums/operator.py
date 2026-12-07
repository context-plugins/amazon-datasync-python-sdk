from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Operator(str, Enum):
    """The operator that is used to compare filter values (for example, Equals or Contains)."""

    EQUALS = "Equals"
    NOT_EQUALS = "NotEquals"
    IN = "In"
    LESS_THAN_OR_EQUAL = "LessThanOrEqual"
    LESS_THAN = "LessThan"
    GREATER_THAN_OR_EQUAL = "GreaterThanOrEqual"
    GREATER_THAN = "GreaterThan"
    CONTAINS = "Contains"
    NOT_CONTAINS = "NotContains"
    BEGINS_WITH = "BeginsWith"

    __str__ = str.__str__


OperatorOrStr: TypeAlias = Annotated[Operator | str, open_enum_validator(Operator)]
