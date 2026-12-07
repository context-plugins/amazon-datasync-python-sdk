from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalException(SdkBaseModel):
    message: Optional[str] = UNSET
    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")


class InternalExceptionDict(TypedDict):
    message: NotRequired[str]
    error_code: NotRequired[str]
