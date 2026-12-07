from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLocationNfsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLocationNfsError:
    def map(self, status_code: int, content: bytes) -> DescribeLocationNfsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_location_nfs_error_mapper: Final[ErrorMapper[DescribeLocationNfsErrorBody]] = _DescribeLocationNfsError()
