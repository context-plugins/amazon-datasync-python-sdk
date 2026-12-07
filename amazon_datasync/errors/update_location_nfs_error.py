from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLocationNfsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLocationNfsError:
    def map(self, status_code: int, content: bytes) -> UpdateLocationNfsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_location_nfs_error_mapper: Final[ErrorMapper[UpdateLocationNfsErrorBody]] = _UpdateLocationNfsError()
