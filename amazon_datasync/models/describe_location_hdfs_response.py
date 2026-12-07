from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict
from .enums.authentication_type_aws_data_sync_location_hdf_api import AuthenticationTypeAwsDataSyncLocationHdfApiOrStr
from .hdfs_name_node import HdfsNameNode, HdfsNameNodeDict
from .managed_secret_config import ManagedSecretConfig, ManagedSecretConfigDict
from .qop_configuration import QopConfiguration, QopConfigurationDict


class DescribeLocationHdfsResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of the HDFS location."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """The URI of the HDFS location."""

    name_nodes: Optional[list[HdfsNameNode]] = Field(default=UNSET, alias="NameNodes")
    """The NameNode that manages the HDFS namespace."""

    block_size: Optional[int] = Field(default=UNSET, alias="BlockSize")
    """The size of the data blocks to write into the HDFS cluster."""

    replication_factor: Optional[int] = Field(default=UNSET, alias="ReplicationFactor")
    """The number of DataNodes to replicate the data to when writing to the HDFS cluster."""

    kms_key_provider_uri: Optional[str] = Field(default=UNSET, alias="KmsKeyProviderUri")
    """The URI of the HDFS cluster's Key Management Server (KMS)."""

    qop_configuration: Optional[QopConfiguration] = Field(default=UNSET, alias="QopConfiguration")
    authentication_type: Optional[AuthenticationTypeAwsDataSyncLocationHdfApiOrStr] = Field(
        default=UNSET, alias="AuthenticationType"
    )
    """The type of authentication used to determine the identity of the user."""

    simple_user: Optional[str] = Field(default=UNSET, alias="SimpleUser")
    """The user name to identify the client on the host operating system. This parameter is used if the
    AuthenticationType is defined as SIMPLE."""

    kerberos_principal: Optional[str] = Field(default=UNSET, alias="KerberosPrincipal")
    """The Kerberos principal with access to the files and folders on the HDFS cluster. This parameter is used if the
    AuthenticationType is defined as KERBEROS."""

    agent_arns: Optional[list[str]] = Field(default=UNSET, alias="AgentArns")
    """The ARNs of the DataSync agents that can connect with your HDFS cluster."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that the HDFS location was created."""

    managed_secret_config: Optional[ManagedSecretConfig] = Field(default=UNSET, alias="ManagedSecretConfig")
    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")


class DescribeLocationHdfsResponseDict(TypedDict):
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
    name_nodes: NotRequired[list[HdfsNameNodeDict]]
    block_size: NotRequired[int]
    replication_factor: NotRequired[int]
    kms_key_provider_uri: NotRequired[str]
    qop_configuration: NotRequired[QopConfigurationDict]
    authentication_type: NotRequired[AuthenticationTypeAwsDataSyncLocationHdfApiOrStr]
    simple_user: NotRequired[str]
    kerberos_principal: NotRequired[str]
    agent_arns: NotRequired[list[str]]
    creation_time: NotRequired[RFC3339DateTime]
    managed_secret_config: NotRequired[ManagedSecretConfigDict]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
