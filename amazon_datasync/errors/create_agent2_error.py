from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateAgent2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateAgent2Error:
    def map(self, status_code: int, content: bytes) -> CreateAgent2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_agent2_error_mapper: Final[ErrorMapper[CreateAgent2ErrorBody]] = _CreateAgent2Error()
