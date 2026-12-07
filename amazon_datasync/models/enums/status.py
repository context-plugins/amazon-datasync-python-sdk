from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The status of an agent. If the status is ONLINE, the agent is configured properly and ready to use. If the status
    is OFFLINE, the agent has been out of contact with DataSync for five minutes or longer. This can happen for a few
    reasons. For more information, see What do I do if my agent is offline?"""

    ONLINE = "ONLINE"
    OFFLINE = "OFFLINE"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
