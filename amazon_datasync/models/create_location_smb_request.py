from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict
from .enums.authentication_type_aws_data_sync_location_smb_api import AuthenticationTypeAwsDataSyncLocationSmbApiOrStr
from .smb_mount_options import SmbMountOptions, SmbMountOptionsDict
from .tag_list_entry import TagListEntry, TagListEntryDict


class CreateLocationSmbRequest(SdkBaseModel):
    subdirectory: str = Field(alias="Subdirectory")
    """Specifies the name of the share exported by your SMB file server where DataSync will read or write data. You can
    include a subdirectory in the share path (for example, /path/to/subdirectory). Make sure that other SMB clients in
    your network can also mount this path. To copy all data in the subdirectory, DataSync must be able to mount the SMB
    share and access all of its data. For more information, see Providing DataSync access to SMB file servers."""

    server_hostname: str = Field(alias="ServerHostname")
    """Specifies the domain name or IP address (IPv4 or IPv6) of the SMB file server that your DataSync agent connects
    to. If you're using Kerberos authentication, you must specify a domain name."""

    user: Optional[str] = Field(default=UNSET, alias="User")
    """Specifies the user that can mount and access the files, folders, and file metadata in your SMB file server. This
    parameter applies only if AuthenticationType is set to NTLM. For information about choosing a user with the right
    level of access for your transfer, see Providing DataSync access to SMB file servers."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """Specifies the Windows domain name that your SMB file server belongs to. This parameter applies only if
    AuthenticationType is set to NTLM. If you have multiple domains in your environment, configuring this parameter
    makes sure that DataSync connects to the right file server."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """Specifies the password of the user who can mount your SMB file server and has permission to access the files and
    folders involved in your transfer. This parameter applies only if AuthenticationType is set to NTLM."""

    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")
    agent_arns: list[str] = Field(alias="AgentArns")
    """Specifies the DataSync agent (or agents) that can connect to your SMB file server. You specify an agent by using
    its Amazon Resource Name (ARN)."""

    mount_options: Optional[SmbMountOptions] = Field(default=UNSET, alias="MountOptions")
    tags: Optional[list[TagListEntry]] = Field(default=UNSET, alias="Tags")
    """Specifies labels that help you categorize, filter, and search for your Amazon Web Services resources. We
    recommend creating at least a name tag for your location."""

    authentication_type: Optional[AuthenticationTypeAwsDataSyncLocationSmbApiOrStr] = Field(
        default=UNSET, alias="AuthenticationType"
    )
    """Specifies the authentication protocol that DataSync uses to connect to your SMB file server. DataSync supports
    NTLM (default) and KERBEROS authentication. For more information, see Providing DataSync access to SMB file
    servers."""

    dns_ip_addresses: Optional[list[str]] = Field(default=UNSET, alias="DnsIpAddresses")
    """Specifies the IPv4 or IPv6 addresses for the DNS servers that your SMB file server belongs to. This parameter
    applies only if AuthenticationType is set to KERBEROS. If you have multiple domains in your environment, configuring
    this parameter makes sure that DataSync connects to the right SMB file server."""

    kerberos_principal: Optional[str] = Field(default=UNSET, alias="KerberosPrincipal")
    """Specifies a Kerberos principal, which is an identity in your Kerberos realm that has permission to access the
    files, folders, and file metadata in your SMB file server. A Kerberos principal might look like
    HOST/kerberosuser@MYDOMAIN.ORG. Principal names are case sensitive. Your DataSync task execution will fail if the
    principal that you specify for this parameter doesn’t exactly match the principal that you use to create the keytab
    file."""

    kerberos_keytab: Optional[str] = Field(default=UNSET, alias="KerberosKeytab")
    """Specifies your Kerberos key table (keytab) file, which includes mappings between your Kerberos principal and
    encryption keys. To avoid task execution errors, make sure that the Kerberos principal that you use to create the
    keytab file matches exactly what you specify for KerberosPrincipal."""

    kerberos_krb5_conf: Optional[str] = Field(default=UNSET, alias="KerberosKrb5Conf")
    """Specifies a Kerberos configuration file (krb5.conf) that defines your Kerberos realm configuration. The file must
    be base64 encoded. If you're using the CLI, the encoding is done for you."""


class CreateLocationSmbRequestDict(TypedDict):
    subdirectory: str
    server_hostname: str
    user: NotRequired[str]
    domain: NotRequired[str]
    password: NotRequired[str]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
    agent_arns: list[str]
    mount_options: NotRequired[SmbMountOptionsDict]
    tags: NotRequired[list[TagListEntryDict]]
    authentication_type: NotRequired[AuthenticationTypeAwsDataSyncLocationSmbApiOrStr]
    dns_ip_addresses: NotRequired[list[str]]
    kerberos_principal: NotRequired[str]
    kerberos_keytab: NotRequired[str]
    kerberos_krb5_conf: NotRequired[str]
