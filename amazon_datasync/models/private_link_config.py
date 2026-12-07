from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrivateLinkConfig(SdkBaseModel):
    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """Specifies the ID of the VPC service endpoint that's recorded for your agent. The endpoint ID is informational and
    isn't verified by DataSync. Your agent communicates through the private IP address in PrivateLinkEndpoint, which is
    set when you activate the agent."""

    private_link_endpoint: Optional[str] = Field(default=UNSET, alias="PrivateLinkEndpoint")
    """Specifies the VPC endpoint provided by Amazon Web Services PrivateLink that your agent connects to."""

    subnet_arns: Optional[list[str]] = Field(default=UNSET, alias="SubnetArns")
    """Specifies the ARN of the subnet where DataSync creates the network interfaces that handle data transfer traffic
    for your tasks. You can only specify one ARN. The subnet doesn't have to be the subnet that contains your VPC
    endpoint."""

    security_group_arns: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupArns")
    """Specifies the Amazon Resource Names (ARN) of the security group that provides DataSync access to your VPC
    endpoint. You can only specify one ARN."""


class PrivateLinkConfigDict(TypedDict):
    vpc_endpoint_id: NotRequired[str]
    private_link_endpoint: NotRequired[str]
    subnet_arns: NotRequired[list[str]]
    security_group_arns: NotRequired[list[str]]
