from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateTaskExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateTaskExecutionError:
    def map(self, status_code: int, content: bytes) -> UpdateTaskExecutionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_task_execution_error_mapper: Final[ErrorMapper[UpdateTaskExecutionErrorBody]] = _UpdateTaskExecutionError()
