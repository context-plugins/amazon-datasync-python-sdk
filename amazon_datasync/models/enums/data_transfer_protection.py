from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataTransferProtection(str, Enum):
    """The data transfer protection setting configured on the HDFS cluster. This setting corresponds to your
    dfs.data.transfer.protection setting in the hdfs-site.xml file on your Hadoop cluster."""

    DISABLED = "DISABLED"
    AUTHENTICATION = "AUTHENTICATION"
    INTEGRITY = "INTEGRITY"
    PRIVACY = "PRIVACY"

    __str__ = str.__str__


DataTransferProtectionOrStr: TypeAlias = Annotated[
    DataTransferProtection | str, open_enum_validator(DataTransferProtection)
]
