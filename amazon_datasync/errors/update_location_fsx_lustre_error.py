from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLocationFsxLustreErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLocationFsxLustreError:
    def map(self, status_code: int, content: bytes) -> UpdateLocationFsxLustreErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_location_fsx_lustre_error_mapper: Final[
    ErrorMapper[UpdateLocationFsxLustreErrorBody]
] = _UpdateLocationFsxLustreError()
