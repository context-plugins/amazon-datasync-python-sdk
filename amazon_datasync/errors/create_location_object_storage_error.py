from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLocationObjectStorageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLocationObjectStorageError:
    def map(self, status_code: int, content: bytes) -> CreateLocationObjectStorageErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_location_object_storage_error_mapper: Final[
    ErrorMapper[CreateLocationObjectStorageErrorBody]
] = _CreateLocationObjectStorageError()
