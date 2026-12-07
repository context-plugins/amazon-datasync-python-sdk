from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLocationHdfsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLocationHdfsError:
    def map(self, status_code: int, content: bytes) -> DescribeLocationHdfsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_location_hdfs_error_mapper: Final[ErrorMapper[DescribeLocationHdfsErrorBody]] = _DescribeLocationHdfsError()
