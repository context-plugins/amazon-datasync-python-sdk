from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAgentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAgentsError:
    def map(self, status_code: int, content: bytes) -> ListAgentsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_agents_error_mapper: Final[ErrorMapper[ListAgentsErrorBody]] = _ListAgentsError()
