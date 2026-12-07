from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLocationS3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLocationS3Error:
    def map(self, status_code: int, content: bytes) -> UpdateLocationS3ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_location_s3_error_mapper: Final[ErrorMapper[UpdateLocationS3ErrorBody]] = _UpdateLocationS3Error()
