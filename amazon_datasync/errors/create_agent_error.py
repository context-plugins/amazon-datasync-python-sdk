from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateAgentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateAgentError:
    def map(self, status_code: int, content: bytes) -> CreateAgentErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_agent_error_mapper: Final[ErrorMapper[CreateAgentErrorBody]] = _CreateAgentError()
