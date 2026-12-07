from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLocationObjectStorageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLocationObjectStorageError:
    def map(self, status_code: int, content: bytes) -> UpdateLocationObjectStorageErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_location_object_storage_error_mapper: Final[
    ErrorMapper[UpdateLocationObjectStorageErrorBody]
] = _UpdateLocationObjectStorageError()
