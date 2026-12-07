from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict
from .enums.server_protocol import ServerProtocolOrStr
from .object_storage_federated_identity_config import (
    ObjectStorageFederatedIdentityConfig,
    ObjectStorageFederatedIdentityConfigDict,
)
from .tag_list_entry import TagListEntry, TagListEntryDict


class CreateLocationObjectStorageRequest(SdkBaseModel):
    server_hostname: str = Field(alias="ServerHostname")
    """Specifies the domain name or IP address (IPv4 or IPv6) of the object storage server that your DataSync agent
    connects to."""

    server_port: Optional[int] = Field(default=UNSET, alias="ServerPort")
    """Specifies the port that your object storage server accepts inbound network traffic on (for example, port 443)."""

    server_protocol: Optional[ServerProtocolOrStr] = Field(default=UNSET, alias="ServerProtocol")
    """Specifies the protocol that your object storage server uses to communicate. If not specified, the default value
    is HTTPS."""

    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies the object prefix for your object storage server. If this is a source location, DataSync only copies
    objects with this prefix. If this is a destination location, DataSync writes all objects with this prefix."""

    bucket_name: str = Field(alias="BucketName")
    """Specifies the name of the object storage bucket involved in the transfer."""

    access_key: Optional[str] = Field(default=UNSET, alias="AccessKey")
    """Specifies the access key (for example, a user name) if credentials are required to authenticate with the object
    storage server."""

    secret_key: Optional[str] = Field(default=UNSET, alias="SecretKey")
    """Specifies the secret key (for example, a password) if credentials are required to authenticate with the object
    storage server. If you provide a secret using SecretKey, but do not provide secret configuration details using
    CmkSecretConfig or CustomSecretConfig, then DataSync stores the token using your Amazon Web Services account's
    Secrets Manager secret."""

    federated_identity: Optional[ObjectStorageFederatedIdentityConfig] = Field(default=UNSET, alias="FederatedIdentity")
    agent_arns: Optional[list[str]] = Field(default=UNSET, alias="AgentArns")
    """(Optional) Specifies the Amazon Resource Names (ARNs) of the DataSync agents that can connect with your object
    storage system. If you are setting up an agentless cross-cloud transfer, you do not need to specify a value for this
    parameter. Make sure you configure this parameter correctly when you first create your storage location. You cannot
    add or remove agents from a storage location after you create it."""

    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """Specifies the key-value pair that represents a tag that you want to add to the resource. Tags can help you
    manage, filter, and search for your resources. We recommend creating a name tag for your location."""

    server_certificate: Optional[str] = Field(default=UNSET, alias="ServerCertificate")
    """Specifies a certificate chain for DataSync to authenticate with your object storage system if the system uses a
    private or self-signed certificate authority (CA). You must specify a single .pem file with a full certificate chain
    (for example, file:///home/user/.ssh/object_storage_certificates.pem). The certificate chain might include: The
    object storage system's certificate All intermediate certificates (if there are any) The root certificate of the
    signing CA You can concatenate your certificates into a .pem file (which can be up to 32768 bytes before base64
    encoding). The following example c"""

    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")


class CreateLocationObjectStorageRequestDict(TypedDict):
    server_hostname: str
    server_port: NotRequired[int]
    server_protocol: NotRequired[ServerProtocolOrStr]
    subdirectory: NotRequired[str]
    bucket_name: str
    access_key: NotRequired[str]
    secret_key: NotRequired[str]
    federated_identity: NotRequired[ObjectStorageFederatedIdentityConfigDict]
    agent_arns: NotRequired[list[str]]
    tags: NotRequired[list[TagListEntryDict]]
    server_certificate: NotRequired[str]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
