from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RpcProtection(str, Enum):
    """The RPC protection setting configured on the HDFS cluster. This setting corresponds to your hadoop.rpc.protection
    setting in your core-site.xml file on your Hadoop cluster."""

    DISABLED = "DISABLED"
    AUTHENTICATION = "AUTHENTICATION"
    INTEGRITY = "INTEGRITY"
    PRIVACY = "PRIVACY"

    __str__ = str.__str__


RpcProtectionOrStr: TypeAlias = Annotated[RpcProtection | str, open_enum_validator(RpcProtection)]
