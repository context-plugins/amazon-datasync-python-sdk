from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HdfsNameNode(SdkBaseModel):
    hostname: str = Field(alias="Hostname")
    """The hostname of the NameNode in the HDFS cluster. This value is the IP address or Domain Name Service (DNS) name
    of the NameNode. An agent that's installed on-premises uses this hostname to communicate with the NameNode in the
    network."""

    port: int = Field(alias="Port")
    """The port that the NameNode uses to listen to client requests."""


class HdfsNameNodeDict(TypedDict):
    hostname: str
    port: int
