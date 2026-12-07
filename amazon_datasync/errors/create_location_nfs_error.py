from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLocationNfsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLocationNfsError:
    def map(self, status_code: int, content: bytes) -> CreateLocationNfsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_location_nfs_error_mapper: Final[ErrorMapper[CreateLocationNfsErrorBody]] = _CreateLocationNfsError()
