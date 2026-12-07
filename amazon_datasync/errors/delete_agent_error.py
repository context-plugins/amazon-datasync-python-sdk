from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAgentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAgentError:
    def map(self, status_code: int, content: bytes) -> DeleteAgentErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_agent_error_mapper: Final[ErrorMapper[DeleteAgentErrorBody]] = _DeleteAgentError()
