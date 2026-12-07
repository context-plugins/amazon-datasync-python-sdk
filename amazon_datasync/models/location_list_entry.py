from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LocationListEntry(SdkBaseModel):
    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The Amazon Resource Name (ARN) of the location. For Network File System (NFS) or Amazon EFS, the location is the
    export path. For Amazon S3, the location is the prefix path that you want to mount and use as the root of the
    location."""

    location_uri: Optional[str] = Field(default=UNSET, alias="LocationUri")
    """Represents a list of URIs of a location. LocationUri returns an array that contains a list of locations when the
    ListLocations operation is called. Format: TYPE://GLOBAL_ID/SUBDIR. TYPE designates the type of location (for
    example, nfs or s3). GLOBAL_ID is the globally unique identifier of the resource that backs the location. An example
    for EFS is us-east-2.fs-abcd1234. An example for Amazon S3 is the bucket name, such as myBucket. An example for NFS
    is a valid IPv4 or IPv6 address or a hostname that is compliant with DNS. SUBDIR is a valid file system path,
    delimited by forward slashes as is"""


class LocationListEntryDict(TypedDict):
    location_arn: NotRequired[str]
    location_uri: NotRequired[str]
