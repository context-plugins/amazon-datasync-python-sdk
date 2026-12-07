from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLocationAzureBlobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLocationAzureBlobError:
    def map(self, status_code: int, content: bytes) -> CreateLocationAzureBlobErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_location_azure_blob_error_mapper: Final[
    ErrorMapper[CreateLocationAzureBlobErrorBody]
] = _CreateLocationAzureBlobError()
