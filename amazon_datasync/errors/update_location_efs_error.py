from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLocationEfsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLocationEfsError:
    def map(self, status_code: int, content: bytes) -> UpdateLocationEfsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_location_efs_error_mapper: Final[ErrorMapper[UpdateLocationEfsErrorBody]] = _UpdateLocationEfsError()
