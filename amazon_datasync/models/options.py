from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.atime import AtimeOrStr
from .enums.gid import GidOrStr
from .enums.log_level import LogLevelOrStr
from .enums.mtime import MtimeOrStr
from .enums.object_metadata import ObjectMetadataOrStr
from .enums.object_tags import ObjectTagsOrStr
from .enums.overwrite_mode import OverwriteModeOrStr
from .enums.posix_permissions import PosixPermissionsOrStr
from .enums.preserve_deleted_files import PreserveDeletedFilesOrStr
from .enums.preserve_devices import PreserveDevicesOrStr
from .enums.security_descriptor_copy_flags import SecurityDescriptorCopyFlagsOrStr
from .enums.task_queueing import TaskQueueingOrStr
from .enums.transfer_mode import TransferModeOrStr
from .enums.uid import UidOrStr
from .enums.verify_mode import VerifyModeOrStr


class Options(SdkBaseModel):
    verify_mode: Optional[VerifyModeOrStr] = Field(default=UNSET, alias="VerifyMode")
    """Specifies if and how DataSync checks the integrity of your data at the end of your transfer.
    ONLY_FILES_TRANSFERRED (recommended) - DataSync calculates the checksum of transferred data (including metadata) at
    the source location. At the end of the transfer, DataSync then compares this checksum to the checksum calculated on
    that data at the destination. This is the default option for Enhanced mode tasks. We recommend this option when
    transferring to S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive storage classes. For more information, see
    Storage class considerations with Amazon S3 loc"""

    overwrite_mode: Optional[OverwriteModeOrStr] = Field(default=UNSET, alias="OverwriteMode")
    """Specifies whether DataSync should modify or preserve data at the destination location. ALWAYS (default) -
    DataSync modifies data in the destination location when source data (including metadata) has changed. If DataSync
    overwrites objects, you might incur additional charges for certain Amazon S3 storage classes (for example, for
    retrieval or early deletion). For more information, see Storage class considerations with Amazon S3 transfers. NEVER
    - DataSync doesn't overwrite data in the destination location even if the source data has changed. You can use this
    option to protect against overwritin"""

    atime: Optional[AtimeOrStr] = Field(default=UNSET, alias="Atime")
    """Specifies whether to preserve metadata indicating the last time a file was read or written to. The behavior of
    Atime isn't fully standard across platforms, so DataSync can only do this on a best-effort basis. BEST_EFFORT
    (default) - DataSync attempts to preserve the original Atime attribute on all source files (that is, the version
    before the PREPARING steps of the task execution). This option is recommended. NONE - Ignores Atime. The following
    applies only to Basic mode tasks: If Atime is set to BEST_EFFORT, Mtime must be set to PRESERVE. If Atime is set to
    NONE, Mtime must also be NONE. Enha"""

    mtime: Optional[MtimeOrStr] = Field(default=UNSET, alias="Mtime")
    """Specifies whether to preserve metadata indicating the last time that a file was written to before the PREPARING
    step of your task execution. This option is required when you need to run the a task more than once. PRESERVE
    (default) - Preserves original Mtime, which is recommended. NONE - Ignores Mtime. The following applies only to
    Basic mode tasks: If Mtime is set to PRESERVE, Atime must be set to BEST_EFFORT. If Mtime is set to NONE, Atime must
    also be set to NONE. Enhanced mode tasks don't support Mtime set to NONE."""

    uid: Optional[UidOrStr] = Field(default=UNSET, alias="Uid")
    """Specifies the POSIX user ID (UID) of the file's owner. INT_VALUE (default) - Preserves the integer value of UID
    and group ID (GID), which is recommended. NONE - Ignores UID and GID. For more information, see Metadata copied by
    DataSync."""

    gid: Optional[GidOrStr] = Field(default=UNSET, alias="Gid")
    """Specifies the POSIX group ID (GID) of the file's owners. INT_VALUE (default) - Preserves the integer value of
    user ID (UID) and GID, which is recommended. NONE - Ignores UID and GID. For more information, see Understanding how
    DataSync handles file and object metadata."""

    preserve_deleted_files: Optional[PreserveDeletedFilesOrStr] = Field(default=UNSET, alias="PreserveDeletedFiles")
    """Specifies whether files in the destination location that don't exist in the source should be preserved. This
    option can affect your Amazon S3 storage cost. If your task deletes objects, you might incur minimum storage
    duration charges for certain storage classes. For detailed information, see Considerations when working with Amazon
    S3 storage classes in DataSync. PRESERVE (default) - Ignores such destination files, which is recommended. REMOVE -
    Deletes destination files that aren’t present in the source. If you set this parameter to REMOVE, you can't set
    TransferMode to ALL. When you transfer"""

    preserve_devices: Optional[PreserveDevicesOrStr] = Field(default=UNSET, alias="PreserveDevices")
    """Specifies whether DataSync should preserve the metadata of block and character devices in the source location and
    recreate the files with that device name and metadata on the destination. DataSync copies only the name and metadata
    of such devices. DataSync can't copy the actual contents of these devices because they're nonterminal and don't
    return an end-of-file (EOF) marker. NONE (default) - Ignores special devices (recommended). PRESERVE - Preserves
    character and block device metadata. This option currently isn't supported for Amazon EFS."""

    posix_permissions: Optional[PosixPermissionsOrStr] = Field(default=UNSET, alias="PosixPermissions")
    """Specifies which users or groups can access a file for a specific purpose such as reading, writing, or execution
    of the file. For more information, see Understanding how DataSync handles file and object metadata. PRESERVE
    (default) - Preserves POSIX-style permissions, which is recommended. NONE - Ignores POSIX-style permissions.
    DataSync can preserve extant permissions of a source location."""

    bytes_per_second: Optional[int] = Field(default=UNSET, alias="BytesPerSecond")
    """Limits the bandwidth used by a DataSync task. For example, if you want DataSync to use a maximum of 1 MB, set
    this value to 1048576 (=1024*1024)."""

    task_queueing: Optional[TaskQueueingOrStr] = Field(default=UNSET, alias="TaskQueueing")
    """Specifies whether your transfer tasks should be put into a queue during certain scenarios when running multiple
    tasks. This is ENABLED by default."""

    log_level: Optional[LogLevelOrStr] = Field(default=UNSET, alias="LogLevel")
    """Specifies the type of logs that DataSync publishes to a Amazon CloudWatch Logs log group. To specify the log
    group, see CloudWatchLogGroupArn. BASIC - Publishes logs with only basic information (such as transfer errors).
    TRANSFER - Publishes logs for all files or objects that your DataSync task transfers and performs data-integrity
    checks on. OFF - No logs are published."""

    transfer_mode: Optional[TransferModeOrStr] = Field(default=UNSET, alias="TransferMode")
    """Specifies whether DataSync transfers only the data (including metadata) that differs between locations following
    an initial copy or transfers all data every time you run the task. If you're planning on recurring transfers, you
    might only want to transfer what's changed since your previous task execution. CHANGED (default) - After your
    initial full transfer, DataSync copies only the data and metadata that differs between the source and destination
    location. ALL - DataSync copies everything in the source to the destination without comparing differences between
    the locations."""

    security_descriptor_copy_flags: Optional[SecurityDescriptorCopyFlagsOrStr] = Field(
        default=UNSET, alias="SecurityDescriptorCopyFlags"
    )
    """Specifies which components of the SMB security descriptor are copied from source to destination objects. This
    value is only used for transfers between SMB and Amazon FSx for Windows File Server locations or between two FSx for
    Windows File Server locations. For more information, see Understanding how DataSync handles file and object
    metadata. OWNER_DACL (default) - For each copied object, DataSync copies the following metadata: The object owner.
    NTFS discretionary access control lists (DACLs), which determine whether to grant access to an object. DataSync
    won't copy NTFS system access control"""

    object_tags: Optional[ObjectTagsOrStr] = Field(default=UNSET, alias="ObjectTags")
    """Specifies whether you want DataSync to PRESERVE object tags (default behavior) when transferring between object
    storage systems. If you want your DataSync task to ignore object tags, specify the NONE value."""

    object_metadata: Optional[ObjectMetadataOrStr] = Field(default=UNSET, alias="ObjectMetadata")
    """Specifies whether you want DataSync to PRESERVE object metadata (default behavior) when transferring between
    object storage systems. If you want your DataSync task to ignore object metadata, specify the NONE value. Even if
    you specify NONE, metadata for the last modified time is still preserved."""


class OptionsDict(TypedDict):
    verify_mode: NotRequired[VerifyModeOrStr]
    overwrite_mode: NotRequired[OverwriteModeOrStr]
    atime: NotRequired[AtimeOrStr]
    mtime: NotRequired[MtimeOrStr]
    uid: NotRequired[UidOrStr]
    gid: NotRequired[GidOrStr]
    preserve_deleted_files: NotRequired[PreserveDeletedFilesOrStr]
    preserve_devices: NotRequired[PreserveDevicesOrStr]
    posix_permissions: NotRequired[PosixPermissionsOrStr]
    bytes_per_second: NotRequired[int]
    task_queueing: NotRequired[TaskQueueingOrStr]
    log_level: NotRequired[LogLevelOrStr]
    transfer_mode: NotRequired[TransferModeOrStr]
    security_descriptor_copy_flags: NotRequired[SecurityDescriptorCopyFlagsOrStr]
    object_tags: NotRequired[ObjectTagsOrStr]
    object_metadata: NotRequired[ObjectMetadataOrStr]
