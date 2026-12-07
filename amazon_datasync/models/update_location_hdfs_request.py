from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict
from .enums.authentication_type_aws_data_sync_location_hdf_api import AuthenticationTypeAwsDataSyncLocationHdfApiOrStr
from .hdfs_name_node import HdfsNameNode, HdfsNameNodeDict
from .qop_configuration import QopConfiguration, QopConfigurationDict


class UpdateLocationHdfsRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """The Amazon Resource Name (ARN) of the source HDFS cluster location."""

    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """A subdirectory in the HDFS cluster. This subdirectory is used to read data from or write data to the HDFS
    cluster."""

    name_nodes: Optional[list[HdfsNameNode]] = Field(default=UNSET, alias="NameNodes")
    """The NameNode that manages the HDFS namespace. The NameNode performs operations such as opening, closing, and
    renaming files and directories. The NameNode contains the information to map blocks of data to the DataNodes. The
    number of NameNodes you can specify depends on the task mode: Enhanced mode – You can specify multiple NameNodes for
    HDFS High Availability (HA) configurations. Basic mode – You can specify only one NameNode."""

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
    """The user name used to identify the client on the host operating system."""

    kerberos_principal: Optional[str] = Field(default=UNSET, alias="KerberosPrincipal")
    """The Kerberos principal with access to the files and folders on the HDFS cluster."""

    kerberos_keytab: Optional[str] = Field(default=UNSET, alias="KerberosKeytab")
    """The Kerberos key table (keytab) that contains mappings between the defined Kerberos principal and the encrypted
    keys. You can load the keytab from a file by providing the file's address."""

    kerberos_krb5_conf: Optional[str] = Field(default=UNSET, alias="KerberosKrb5Conf")
    """The krb5.conf file that contains the Kerberos configuration information. You can load the krb5.conf file by
    providing the file's address. If you're using the CLI, it performs the base64 encoding for you. Otherwise, provide
    the base64-encoded text."""

    agent_arns: Optional[list[str]] = Field(default=UNSET, alias="AgentArns")
    """The Amazon Resource Names (ARNs) of the DataSync agents that can connect to your HDFS cluster."""

    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")


class UpdateLocationHdfsRequestDict(TypedDict):
    location_arn: str
    subdirectory: NotRequired[str]
    name_nodes: NotRequired[list[HdfsNameNodeDict]]
    block_size: NotRequired[int]
    replication_factor: NotRequired[int]
    kms_key_provider_uri: NotRequired[str]
    qop_configuration: NotRequired[QopConfigurationDict]
    authentication_type: NotRequired[AuthenticationTypeAwsDataSyncLocationHdfApiOrStr]
    simple_user: NotRequired[str]
    kerberos_principal: NotRequired[str]
    kerberos_keytab: NotRequired[str]
    kerberos_krb5_conf: NotRequired[str]
    agent_arns: NotRequired[list[str]]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
