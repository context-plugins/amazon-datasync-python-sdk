from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict
from .enums.server_protocol_describe_location_object_storage_response import (
    ServerProtocolDescribeLocationObjectStorageResponseOrStr,
)
from .managed_secret_config import ManagedSecretConfig, ManagedSecretConfigDict
from .object_storage_federated_identity_config import (
    ObjectStorageFederatedIdentityConfig,
    ObjectStorageFederatedIdentityConfigDict,
)


class DescribeLocationObjectStorageResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the object storage system location."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """The URI of the object storage system location."""

    access_key: Optional[str] = Field(default=UNSET, alias="AccessKey")
    """The access key (for example, a user name) required to authenticate with the object storage system."""

    federated_identity: Optional[ObjectStorageFederatedIdentityConfig] = Field(default=UNSET, alias="FederatedIdentity")
    server_port: Optional[int] = Field(default=UNSET, alias="ServerPort")
    """The port that your object storage server accepts inbound network traffic on (for example, port 443)."""

    server_protocol: Optional[ServerProtocolDescribeLocationObjectStorageResponseOrStr] = Field(
        default=UNSET, alias="ServerProtocol"
    )
    """The protocol that your object storage system uses to communicate."""

    agent_arns: Optional[list[str]] = Field(default=UNSET, alias="AgentArns")
    """The ARNs of the DataSync agents that can connect with your object storage system."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that the location was created."""

    server_certificate: Optional[str] = Field(default=UNSET, alias="ServerCertificate")
    """The certificate chain for DataSync to authenticate with your object storage system if the system uses a private
    or self-signed certificate authority (CA)."""

    managed_secret_config: Optional[ManagedSecretConfig] = Field(default=UNSET, alias="ManagedSecretConfig")
    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")


class DescribeLocationObjectStorageResponseDict(TypedDict):
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
    access_key: NotRequired[str]
    federated_identity: NotRequired[ObjectStorageFederatedIdentityConfigDict]
    server_port: NotRequired[int]
    server_protocol: NotRequired[ServerProtocolDescribeLocationObjectStorageResponseOrStr]
    agent_arns: NotRequired[list[str]]
    creation_time: NotRequired[RFC3339DateTime]
    server_certificate: NotRequired[str]
    managed_secret_config: NotRequired[ManagedSecretConfigDict]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
