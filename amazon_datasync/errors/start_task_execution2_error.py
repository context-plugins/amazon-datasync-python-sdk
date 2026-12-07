from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartTaskExecution2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartTaskExecution2Error:
    def map(self, status_code: int, content: bytes) -> StartTaskExecution2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_task_execution2_error_mapper: Final[ErrorMapper[StartTaskExecution2ErrorBody]] = _StartTaskExecution2Error()
