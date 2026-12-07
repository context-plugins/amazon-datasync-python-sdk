from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .azure_blob_sas_configuration import AzureBlobSasConfiguration, AzureBlobSasConfigurationDict
from .azure_federated_identity_config import AzureFederatedIdentityConfig, AzureFederatedIdentityConfigDict
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict
from .enums.access_tier import AccessTierOrStr
from .enums.authentication_type import AuthenticationTypeOrStr
from .enums.blob_type import BlobTypeOrStr


class UpdateLocationAzureBlobRequest(SdkBaseModel):
    location_arn: str = Field(alias="LocationArn")
    """Specifies the ARN of the Azure Blob Storage transfer location that you're updating."""

    subdirectory: Optional[str] = Field(default=UNSET, alias="Subdirectory")
    """Specifies path segments if you want to limit your transfer to a virtual directory in your container (for example,
    /my/images)."""

    authentication_type: Optional[AuthenticationTypeOrStr] = Field(default=UNSET, alias="AuthenticationType")
    """Specifies the authentication method DataSync uses to access your Azure Blob Storage. DataSync can access blob
    storage using a shared access signature (SAS) or an OpenID Connect (OIDC) token."""

    sas_configuration: Optional[AzureBlobSasConfiguration] = Field(default=UNSET, alias="SasConfiguration")
    federated_identity: Optional[AzureFederatedIdentityConfig] = Field(default=UNSET, alias="FederatedIdentity")
    blob_type: Optional[BlobTypeOrStr] = Field(default=UNSET, alias="BlobType")
    """Specifies the type of blob that you want your objects or files to be when transferring them into Azure Blob
    Storage. Currently, DataSync only supports moving data into Azure Blob Storage as block blobs. For more information
    on blob types, see the Azure Blob Storage documentation."""

    access_tier: Optional[AccessTierOrStr] = Field(default=UNSET, alias="AccessTier")
    """Specifies the access tier that you want your objects or files transferred into. This only applies when using the
    location as a transfer destination. For more information, see Access tiers."""

    agent_arns: Optional[list[str]] = Field(default=UNSET, alias="AgentArns")
    """(Optional) Specifies the Amazon Resource Name (ARN) of the DataSync agent that can connect with your Azure Blob
    Storage container. If you are setting up an agentless cross-cloud transfer, you do not need to specify a value for
    this parameter. You can specify more than one agent. For more information, see Using multiple agents for your
    transfer. You cannot add or remove agents from a storage location after you initially create it."""

    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")


class UpdateLocationAzureBlobRequestDict(TypedDict):
    location_arn: str
    subdirectory: NotRequired[str]
    authentication_type: NotRequired[AuthenticationTypeOrStr]
    sas_configuration: NotRequired[AzureBlobSasConfigurationDict]
    federated_identity: NotRequired[AzureFederatedIdentityConfigDict]
    blob_type: NotRequired[BlobTypeOrStr]
    access_tier: NotRequired[AccessTierOrStr]
    agent_arns: NotRequired[list[str]]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
