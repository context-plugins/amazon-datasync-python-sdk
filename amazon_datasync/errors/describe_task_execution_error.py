from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTaskExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTaskExecutionError:
    def map(self, status_code: int, content: bytes) -> DescribeTaskExecutionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_task_execution_error_mapper: Final[ErrorMapper[DescribeTaskExecutionErrorBody]] = _DescribeTaskExecutionError()
