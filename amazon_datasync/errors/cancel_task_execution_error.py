from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelTaskExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelTaskExecutionError:
    def map(self, status_code: int, content: bytes) -> CancelTaskExecutionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_task_execution_error_mapper: Final[ErrorMapper[CancelTaskExecutionErrorBody]] = _CancelTaskExecutionError()
