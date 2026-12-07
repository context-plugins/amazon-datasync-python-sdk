from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .azure_federated_identity_config import AzureFederatedIdentityConfig, AzureFederatedIdentityConfigDict
from .cmk_secret_config import CmkSecretConfig, CmkSecretConfigDict
from .custom_secret_config import CustomSecretConfig, CustomSecretConfigDict
from .enums.access_tier_describe_location_azure_blob_response import AccessTierDescribeLocationAzureBlobResponseOrStr
from .enums.authentication_type_describe_location_azure_blob_response import (
    AuthenticationTypeDescribeLocationAzureBlobResponseOrStr,
)
from .enums.blob_type_describe_location_azure_blob_response import BlobTypeDescribeLocationAzureBlobResponseOrStr
from .managed_secret_config import ManagedSecretConfig, ManagedSecretConfigDict


class DescribeLocationAzureBlobResponse(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The ARN of your Azure Blob Storage transfer location."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """The URL of the Azure Blob Storage container involved in your transfer."""

    authentication_type: Optional[AuthenticationTypeDescribeLocationAzureBlobResponseOrStr] = Field(
        default=UNSET, alias="AuthenticationType"
    )
    """The authentication method DataSync uses to access your Azure Blob Storage. DataSync can access blob storage using
    a shared access signature (SAS) or an OpenID Connect (OIDC) token."""

    federated_identity: Optional[AzureFederatedIdentityConfig] = Field(default=UNSET, alias="FederatedIdentity")
    blob_type: Optional[BlobTypeDescribeLocationAzureBlobResponseOrStr] = Field(default=UNSET, alias="BlobType")
    """The type of blob that you want your objects or files to be when transferring them into Azure Blob Storage.
    Currently, DataSync only supports moving data into Azure Blob Storage as block blobs. For more information on blob
    types, see the Azure Blob Storage documentation."""

    access_tier: Optional[AccessTierDescribeLocationAzureBlobResponseOrStr] = Field(default=UNSET, alias="AccessTier")
    """The access tier that you want your objects or files transferred into. This only applies when using the location
    as a transfer destination. For more information, see Access tiers."""

    agent_arns: Optional[list[str]] = Field(default=UNSET, alias="AgentArns")
    """The ARNs of the DataSync agents that can connect with your Azure Blob Storage container."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time that your Azure Blob Storage transfer location was created."""

    managed_secret_config: Optional[ManagedSecretConfig] = Field(default=UNSET, alias="ManagedSecretConfig")
    cmk_secret_config: Optional[CmkSecretConfig] = Field(default=UNSET, alias="CmkSecretConfig")
    custom_secret_config: Optional[CustomSecretConfig] = Field(default=UNSET, alias="CustomSecretConfig")


class DescribeLocationAzureBlobResponseDict(TypedDict):
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
    authentication_type: NotRequired[AuthenticationTypeDescribeLocationAzureBlobResponseOrStr]
    federated_identity: NotRequired[AzureFederatedIdentityConfigDict]
    blob_type: NotRequired[BlobTypeDescribeLocationAzureBlobResponseOrStr]
    access_tier: NotRequired[AccessTierDescribeLocationAzureBlobResponseOrStr]
    agent_arns: NotRequired[list[str]]
    creation_time: NotRequired[RFC3339DateTime]
    managed_secret_config: NotRequired[ManagedSecretConfigDict]
    cmk_secret_config: NotRequired[CmkSecretConfigDict]
    custom_secret_config: NotRequired[CustomSecretConfigDict]
