from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAgentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAgentError:
    def map(self, status_code: int, content: bytes) -> UpdateAgentErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_agent_error_mapper: Final[ErrorMapper[UpdateAgentErrorBody]] = _UpdateAgentError()
