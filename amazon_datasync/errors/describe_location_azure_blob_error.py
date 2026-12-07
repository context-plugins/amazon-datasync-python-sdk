from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLocationAzureBlobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLocationAzureBlobError:
    def map(self, status_code: int, content: bytes) -> DescribeLocationAzureBlobErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_location_azure_blob_error_mapper: Final[
    ErrorMapper[DescribeLocationAzureBlobErrorBody]
] = _DescribeLocationAzureBlobError()
