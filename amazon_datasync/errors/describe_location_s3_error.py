from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLocationS3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLocationS3Error:
    def map(self, status_code: int, content: bytes) -> DescribeLocationS3ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_location_s3_error_mapper: Final[ErrorMapper[DescribeLocationS3ErrorBody]] = _DescribeLocationS3Error()
