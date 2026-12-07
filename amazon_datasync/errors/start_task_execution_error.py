from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartTaskExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartTaskExecutionError:
    def map(self, status_code: int, content: bytes) -> StartTaskExecutionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_task_execution_error_mapper: Final[ErrorMapper[StartTaskExecutionErrorBody]] = _StartTaskExecutionError()
