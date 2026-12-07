from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_list_entry import TagListEntry, TagListEntryDict


class CreateAgentRequest(SdkBaseModel):
    activation_key: str = Field(alias="ActivationKey")
    """Specifies your DataSync agent's activation key. If you don't have an activation key, see Activating your
    agent."""

    agent_name: Optional[str] = Field(default=UNSET, alias="AgentName")
    """Specifies a name for your agent. We recommend specifying a name that you can remember."""

    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We
    recommend creating at least one tag for your agent."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """Specifies the ID of the VPC service endpoint that you're using. For example, a VPC endpoint ID looks like
    vpce-01234d5aff67890e1. The VPC service endpoint you use must include the DataSync service name (for example,
    com.amazonaws.us-east-2.datasync). The endpoint ID is informational. DataSync doesn't verify it or use it to connect
    to your agent. For more information, see Using a single VPC service endpoint across multiple subnets."""

    subnet_arns: Optional[list[str]] = Field(default=UNSET, alias="SubnetArns")
    """Specifies the ARN of the subnet where DataSync creates the network interfaces that handle data transfer traffic
    for your tasks. You can only specify one ARN. The subnet doesn't have to be the subnet that contains your VPC
    service endpoint. The subnet can be one that another Amazon Web Services account shared with you through RAM, in
    which case the ARN must specify the account that owns the subnet. For more information, see Using a single VPC
    service endpoint across multiple subnets."""

    security_group_arns: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupArns")
    """Specifies the Amazon Resource Name (ARN) of the security group that allows traffic between your agent and VPC
    service endpoint. You can only specify one ARN. The ARN must specify your own account, even when the security group
    was shared with you from the account that owns the VPC. The security group must belong to the same VPC as the subnet
    that you specify in SubnetArns."""


class CreateAgentRequestDict(TypedDict):
    activation_key: str
    agent_name: NotRequired[str]
    tags: NotRequired[list[TagListEntryDict]]
    vpc_endpoint_id: NotRequired[str]
    subnet_arns: NotRequired[list[str]]
    security_group_arns: NotRequired[list[str]]
