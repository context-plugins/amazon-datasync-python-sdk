from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLocationFsxOntapErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLocationFsxOntapError:
    def map(self, status_code: int, content: bytes) -> DescribeLocationFsxOntapErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_location_fsx_ontap_error_mapper: Final[
    ErrorMapper[DescribeLocationFsxOntapErrorBody]
] = _DescribeLocationFsxOntapError()
