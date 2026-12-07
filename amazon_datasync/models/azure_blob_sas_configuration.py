from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AzureBlobSasConfiguration(SdkBaseModel):
    token: str = Field(alias="Token")
    """Specifies a SAS token that provides permissions to access your Azure Blob Storage. The token is part of the SAS
    URI string that comes after the storage resource URI and a question mark. A token looks something like this:
    sp=r&st=2023-12-20T14:54:52Z&se=2023-12-20T22:54:52Z&spr=https&sv=2021-06-08&sr=c&sig=aBBKDWQvyuVcTPH9EBp%2FXTI9E%2F%2Fmq171%2BZU178wcwqU%3D"""


class AzureBlobSasConfigurationDict(TypedDict):
    token: str
