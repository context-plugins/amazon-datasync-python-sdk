from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLocationFsxOpenZfsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLocationFsxOpenZfsError:
    def map(self, status_code: int, content: bytes) -> UpdateLocationFsxOpenZfsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_location_fsx_open_zfs_error_mapper: Final[
    ErrorMapper[UpdateLocationFsxOpenZfsErrorBody]
] = _UpdateLocationFsxOpenZfsError()
