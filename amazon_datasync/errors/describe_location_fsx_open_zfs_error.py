from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLocationFsxOpenZfsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLocationFsxOpenZfsError:
    def map(self, status_code: int, content: bytes) -> DescribeLocationFsxOpenZfsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_location_fsx_open_zfs_error_mapper: Final[
    ErrorMapper[DescribeLocationFsxOpenZfsErrorBody]
] = _DescribeLocationFsxOpenZfsError()
