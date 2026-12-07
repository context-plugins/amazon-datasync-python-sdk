from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Ec2Config(SdkBaseModel):
    subnet_arn: str = Field(alias="SubnetArn")
    """Specifies the ARN of a subnet where DataSync creates the network interfaces for managing traffic during your
    transfer. The subnet must be located: In the same virtual private cloud (VPC) as the Amazon EFS file system. In the
    same Availability Zone as at least one mount target for the Amazon EFS file system. You don't need to specify a
    subnet that includes a file system mount target."""

    security_group_arns: list[str] = Field(alias="SecurityGroupArns")
    """Specifies the Amazon Resource Names (ARNs) of the security groups associated with an Amazon EFS file system's
    mount target."""


class Ec2ConfigDict(TypedDict):
    subnet_arn: str
    security_group_arns: list[str]
