from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLocationFsxOpenZfsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLocationFsxOpenZfsError:
    def map(self, status_code: int, content: bytes) -> CreateLocationFsxOpenZfsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_location_fsx_open_zfs_error_mapper: Final[
    ErrorMapper[CreateLocationFsxOpenZfsErrorBody]
] = _CreateLocationFsxOpenZfsError()
