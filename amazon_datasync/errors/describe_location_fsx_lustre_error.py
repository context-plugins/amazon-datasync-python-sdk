from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLocationFsxLustreErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLocationFsxLustreError:
    def map(self, status_code: int, content: bytes) -> DescribeLocationFsxLustreErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_location_fsx_lustre_error_mapper: Final[
    ErrorMapper[DescribeLocationFsxLustreErrorBody]
] = _DescribeLocationFsxLustreError()
