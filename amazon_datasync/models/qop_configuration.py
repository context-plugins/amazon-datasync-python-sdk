from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_transfer_protection import DataTransferProtectionOrStr
from .enums.rpc_protection import RpcProtectionOrStr


class QopConfiguration(SdkBaseModel):
    rpc_protection: Optional[RpcProtectionOrStr] = Field(default=UNSET, alias="RpcProtection")
    """The RPC protection setting configured on the HDFS cluster. This setting corresponds to your hadoop.rpc.protection
    setting in your core-site.xml file on your Hadoop cluster."""

    data_transfer_protection: Optional[DataTransferProtectionOrStr] = Field(
        default=UNSET, alias="DataTransferProtection"
    )
    """The data transfer protection setting configured on the HDFS cluster. This setting corresponds to your
    dfs.data.transfer.protection setting in the hdfs-site.xml file on your Hadoop cluster."""


class QopConfigurationDict(TypedDict):
    rpc_protection: NotRequired[RpcProtectionOrStr]
    data_transfer_protection: NotRequired[DataTransferProtectionOrStr]
