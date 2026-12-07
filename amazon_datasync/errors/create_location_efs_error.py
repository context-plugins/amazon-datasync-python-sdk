from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLocationEfsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLocationEfsError:
    def map(self, status_code: int, content: bytes) -> CreateLocationEfsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_location_efs_error_mapper: Final[ErrorMapper[CreateLocationEfsErrorBody]] = _CreateLocationEfsError()
