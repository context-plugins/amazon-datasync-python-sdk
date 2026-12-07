from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLocationEfsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLocationEfsError:
    def map(self, status_code: int, content: bytes) -> DescribeLocationEfsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_location_efs_error_mapper: Final[ErrorMapper[DescribeLocationEfsErrorBody]] = _DescribeLocationEfsError()
