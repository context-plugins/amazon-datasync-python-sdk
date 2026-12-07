from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTaskError:
    def map(self, status_code: int, content: bytes) -> DescribeTaskErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_task_error_mapper: Final[ErrorMapper[DescribeTaskErrorBody]] = _DescribeTaskError()
