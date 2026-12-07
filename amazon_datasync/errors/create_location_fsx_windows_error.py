from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLocationFsxWindowsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLocationFsxWindowsError:
    def map(self, status_code: int, content: bytes) -> CreateLocationFsxWindowsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_location_fsx_windows_error_mapper: Final[
    ErrorMapper[CreateLocationFsxWindowsErrorBody]
] = _CreateLocationFsxWindowsError()
