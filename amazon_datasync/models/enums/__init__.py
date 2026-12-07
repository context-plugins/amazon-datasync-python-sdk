from .access_tier import AccessTier, AccessTierOrStr
from .access_tier_describe_location_azure_blob_response import (
    AccessTierDescribeLocationAzureBlobResponse,
    AccessTierDescribeLocationAzureBlobResponseOrStr,
)
from .action import Action, ActionOrStr
from .atime import Atime, AtimeOrStr
from .authentication_type import AuthenticationType, AuthenticationTypeOrStr
from .authentication_type_aws_data_sync_location_hdf_api import (
    AuthenticationTypeAwsDataSyncLocationHdfApi,
    AuthenticationTypeAwsDataSyncLocationHdfApiOrStr,
)
from .authentication_type_aws_data_sync_location_smb_api import (
    AuthenticationTypeAwsDataSyncLocationSmbApi,
    AuthenticationTypeAwsDataSyncLocationSmbApiOrStr,
)
from .authentication_type_describe_location_azure_blob_response import (
    AuthenticationTypeDescribeLocationAzureBlobResponse,
    AuthenticationTypeDescribeLocationAzureBlobResponseOrStr,
)
from .authentication_type_describe_location_smb_response import (
    AuthenticationTypeDescribeLocationSmbResponse,
    AuthenticationTypeDescribeLocationSmbResponseOrStr,
)
from .blob_type import BlobType, BlobTypeOrStr
from .blob_type_describe_location_azure_blob_response import (
    BlobTypeDescribeLocationAzureBlobResponse,
    BlobTypeDescribeLocationAzureBlobResponseOrStr,
)
from .data_transfer_protection import DataTransferProtection, DataTransferProtectionOrStr
from .disabled_by import DisabledBy, DisabledByOrStr
from .endpoint_type import EndpointType, EndpointTypeOrStr
from .filter_type import FilterType, FilterTypeOrStr
from .format import Format, FormatOrStr
from .gid import Gid, GidOrStr
from .in_transit_encryption import InTransitEncryption, InTransitEncryptionOrStr
from .in_transit_encryption_describe_location_efs_response import (
    InTransitEncryptionDescribeLocationEfsResponse,
    InTransitEncryptionDescribeLocationEfsResponseOrStr,
)
from .log_level import LogLevel, LogLevelOrStr
from .mtime import Mtime, MtimeOrStr
from .name import Name, NameOrStr
from .name_aws_data_sync_operations_api import NameAwsDataSyncOperationsApi, NameAwsDataSyncOperationsApiOrStr
from .object_metadata import ObjectMetadata, ObjectMetadataOrStr
from .object_tags import ObjectTags, ObjectTagsOrStr
from .object_version_ids import ObjectVersionIds, ObjectVersionIdsOrStr
from .operator import Operator, OperatorOrStr
from .output_type import OutputType, OutputTypeOrStr
from .overwrite_mode import OverwriteMode, OverwriteModeOrStr
from .posix_permissions import PosixPermissions, PosixPermissionsOrStr
from .prepare_status import PrepareStatus, PrepareStatusOrStr
from .preserve_deleted_files import PreserveDeletedFiles, PreserveDeletedFilesOrStr
from .preserve_devices import PreserveDevices, PreserveDevicesOrStr
from .report_level import ReportLevel, ReportLevelOrStr
from .report_level_report_override import ReportLevelReportOverride, ReportLevelReportOverrideOrStr
from .report_level_task_report_config import ReportLevelTaskReportConfig, ReportLevelTaskReportConfigOrStr
from .rpc_protection import RpcProtection, RpcProtectionOrStr
from .s3_storage_class import S3StorageClass, S3StorageClassOrStr
from .s3_storage_class_aws_data_sync_operations_api import (
    S3StorageClassAwsDataSyncOperationsApi,
    S3StorageClassAwsDataSyncOperationsApiOrStr,
)
from .s3_storage_class_update_location_s3_request import (
    S3StorageClassUpdateLocationS3Request,
    S3StorageClassUpdateLocationS3RequestOrStr,
)
from .security_descriptor_copy_flags import SecurityDescriptorCopyFlags, SecurityDescriptorCopyFlagsOrStr
from .server_protocol import ServerProtocol, ServerProtocolOrStr
from .server_protocol_describe_location_object_storage_response import (
    ServerProtocolDescribeLocationObjectStorageResponse,
    ServerProtocolDescribeLocationObjectStorageResponseOrStr,
)
from .server_protocol_update_location_object_storage_request import (
    ServerProtocolUpdateLocationObjectStorageRequest,
    ServerProtocolUpdateLocationObjectStorageRequestOrStr,
)
from .status import Status, StatusOrStr
from .status_aws_data_sync_amazon_datasync_rest_api_api import (
    StatusAwsDataSyncAmazonDatasyncRestApiApi,
    StatusAwsDataSyncAmazonDatasyncRestApiApiOrStr,
)
from .status_aws_data_sync_task_execution_api import (
    StatusAwsDataSyncTaskExecutionApi,
    StatusAwsDataSyncTaskExecutionApiOrStr,
)
from .status_describe_agent_response import StatusDescribeAgentResponse, StatusDescribeAgentResponseOrStr
from .status_describe_task_response import StatusDescribeTaskResponse, StatusDescribeTaskResponseOrStr
from .status_report_result import StatusReportResult, StatusReportResultOrStr
from .status_task_execution_list_entry import StatusTaskExecutionListEntry, StatusTaskExecutionListEntryOrStr
from .status_task_list_entry import StatusTaskListEntry, StatusTaskListEntryOrStr
from .task_mode import TaskMode, TaskModeOrStr
from .task_mode_variant_xvirzk import TaskModeVariantXvirzk, TaskModeVariantXvirzkOrStr
from .task_queueing import TaskQueueing, TaskQueueingOrStr
from .transfer_mode import TransferMode, TransferModeOrStr
from .transfer_status import TransferStatus, TransferStatusOrStr
from .uid import Uid, UidOrStr
from .verify_mode import VerifyMode, VerifyModeOrStr
from .verify_status import VerifyStatus, VerifyStatusOrStr
from .version import Version, VersionOrStr
from .version_smb_mount_options import VersionSmbMountOptions, VersionSmbMountOptionsOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_aws_data_sync_amazon_datasync_rest_api_api import (
    XAmzTargetAwsDataSyncAmazonDatasyncRestApiApi,
    XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr,
)
from .x_amz_target_aws_data_sync_location_azure_blob_api import (
    XAmzTargetAwsDataSyncLocationAzureBlobApi,
    XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr,
)
from .x_amz_target_aws_data_sync_location_ef_api import (
    XAmzTargetAwsDataSyncLocationEfApi,
    XAmzTargetAwsDataSyncLocationEfApiOrStr,
)
from .x_amz_target_aws_data_sync_location_fsx_lustre_api import (
    XAmzTargetAwsDataSyncLocationFsxLustreApi,
    XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr,
)
from .x_amz_target_aws_data_sync_location_fsx_ontap_api import (
    XAmzTargetAwsDataSyncLocationFsxOntapApi,
    XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr,
)
from .x_amz_target_aws_data_sync_location_fsx_open_zf_api import (
    XAmzTargetAwsDataSyncLocationFsxOpenZfApi,
    XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr,
)
from .x_amz_target_aws_data_sync_location_fsx_window_api import (
    XAmzTargetAwsDataSyncLocationFsxWindowApi,
    XAmzTargetAwsDataSyncLocationFsxWindowApiOrStr,
)
from .x_amz_target_aws_data_sync_location_hdf_api import (
    XAmzTargetAwsDataSyncLocationHdfApi,
    XAmzTargetAwsDataSyncLocationHdfApiOrStr,
)
from .x_amz_target_aws_data_sync_location_nf_api import (
    XAmzTargetAwsDataSyncLocationNfApi,
    XAmzTargetAwsDataSyncLocationNfApiOrStr,
)
from .x_amz_target_aws_data_sync_location_object_storage_api import (
    XAmzTargetAwsDataSyncLocationObjectStorageApi,
    XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr,
)
from .x_amz_target_aws_data_sync_location_smb_api import (
    XAmzTargetAwsDataSyncLocationSmbApi,
    XAmzTargetAwsDataSyncLocationSmbApiOrStr,
)
from .x_amz_target_aws_data_sync_operations_api import (
    XAmzTargetAwsDataSyncOperationsApi,
    XAmzTargetAwsDataSyncOperationsApiOrStr,
)
from .x_amz_target_aws_data_sync_task_execution_api import (
    XAmzTargetAwsDataSyncTaskExecutionApi,
    XAmzTargetAwsDataSyncTaskExecutionApiOrStr,
)
from .x_amz_target_create_agent import XAmzTargetCreateAgent, XAmzTargetCreateAgentOrStr
from .x_amz_target_create_location_s3 import XAmzTargetCreateLocationS3, XAmzTargetCreateLocationS3OrStr
from .x_amz_target_create_task import XAmzTargetCreateTask, XAmzTargetCreateTaskOrStr
from .x_amz_target_delete_agent import XAmzTargetDeleteAgent, XAmzTargetDeleteAgentOrStr
from .x_amz_target_delete_location import XAmzTargetDeleteLocation, XAmzTargetDeleteLocationOrStr
from .x_amz_target_delete_task import XAmzTargetDeleteTask, XAmzTargetDeleteTaskOrStr
from .x_amz_target_describe_agent import XAmzTargetDescribeAgent, XAmzTargetDescribeAgentOrStr
from .x_amz_target_describe_location_azure_blob import (
    XAmzTargetDescribeLocationAzureBlob,
    XAmzTargetDescribeLocationAzureBlobOrStr,
)
from .x_amz_target_describe_location_efs import XAmzTargetDescribeLocationEfs, XAmzTargetDescribeLocationEfsOrStr
from .x_amz_target_describe_location_fsx_lustre import (
    XAmzTargetDescribeLocationFsxLustre,
    XAmzTargetDescribeLocationFsxLustreOrStr,
)
from .x_amz_target_describe_location_fsx_ontap import (
    XAmzTargetDescribeLocationFsxOntap,
    XAmzTargetDescribeLocationFsxOntapOrStr,
)
from .x_amz_target_describe_location_fsx_open_zfs import (
    XAmzTargetDescribeLocationFsxOpenZfs,
    XAmzTargetDescribeLocationFsxOpenZfsOrStr,
)
from .x_amz_target_describe_location_fsx_windows import (
    XAmzTargetDescribeLocationFsxWindows,
    XAmzTargetDescribeLocationFsxWindowsOrStr,
)
from .x_amz_target_describe_location_hdfs import XAmzTargetDescribeLocationHdfs, XAmzTargetDescribeLocationHdfsOrStr
from .x_amz_target_describe_location_nfs import XAmzTargetDescribeLocationNfs, XAmzTargetDescribeLocationNfsOrStr
from .x_amz_target_describe_location_object_storage import (
    XAmzTargetDescribeLocationObjectStorage,
    XAmzTargetDescribeLocationObjectStorageOrStr,
)
from .x_amz_target_describe_location_smb import XAmzTargetDescribeLocationSmb, XAmzTargetDescribeLocationSmbOrStr
from .x_amz_target_describe_task import XAmzTargetDescribeTask, XAmzTargetDescribeTaskOrStr
from .x_amz_target_describe_task_execution import XAmzTargetDescribeTaskExecution, XAmzTargetDescribeTaskExecutionOrStr
from .x_amz_target_list_agents import XAmzTargetListAgents, XAmzTargetListAgentsOrStr
from .x_amz_target_list_locations import XAmzTargetListLocations, XAmzTargetListLocationsOrStr
from .x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResource, XAmzTargetListTagsForResourceOrStr
from .x_amz_target_list_task_executions import XAmzTargetListTaskExecutions, XAmzTargetListTaskExecutionsOrStr
from .x_amz_target_list_tasks import XAmzTargetListTasks, XAmzTargetListTasksOrStr
from .x_amz_target_start_task_execution import XAmzTargetStartTaskExecution, XAmzTargetStartTaskExecutionOrStr
from .x_amz_target_tag_resource import XAmzTargetTagResource, XAmzTargetTagResourceOrStr
from .x_amz_target_untag_resource import XAmzTargetUntagResource, XAmzTargetUntagResourceOrStr
from .x_amz_target_update_agent import XAmzTargetUpdateAgent, XAmzTargetUpdateAgentOrStr
from .x_amz_target_update_location_azure_blob import (
    XAmzTargetUpdateLocationAzureBlob,
    XAmzTargetUpdateLocationAzureBlobOrStr,
)
from .x_amz_target_update_location_efs import XAmzTargetUpdateLocationEfs, XAmzTargetUpdateLocationEfsOrStr
from .x_amz_target_update_location_fsx_lustre import (
    XAmzTargetUpdateLocationFsxLustre,
    XAmzTargetUpdateLocationFsxLustreOrStr,
)
from .x_amz_target_update_location_fsx_ontap import (
    XAmzTargetUpdateLocationFsxOntap,
    XAmzTargetUpdateLocationFsxOntapOrStr,
)
from .x_amz_target_update_location_fsx_open_zfs import (
    XAmzTargetUpdateLocationFsxOpenZfs,
    XAmzTargetUpdateLocationFsxOpenZfsOrStr,
)
from .x_amz_target_update_location_fsx_windows import (
    XAmzTargetUpdateLocationFsxWindows,
    XAmzTargetUpdateLocationFsxWindowsOrStr,
)
from .x_amz_target_update_location_hdfs import XAmzTargetUpdateLocationHdfs, XAmzTargetUpdateLocationHdfsOrStr
from .x_amz_target_update_location_nfs import XAmzTargetUpdateLocationNfs, XAmzTargetUpdateLocationNfsOrStr
from .x_amz_target_update_location_object_storage import (
    XAmzTargetUpdateLocationObjectStorage,
    XAmzTargetUpdateLocationObjectStorageOrStr,
)
from .x_amz_target_update_location_s3 import XAmzTargetUpdateLocationS3, XAmzTargetUpdateLocationS3OrStr
from .x_amz_target_update_location_smb import XAmzTargetUpdateLocationSmb, XAmzTargetUpdateLocationSmbOrStr
from .x_amz_target_update_task import XAmzTargetUpdateTask, XAmzTargetUpdateTaskOrStr
from .x_amz_target_update_task_execution import XAmzTargetUpdateTaskExecution, XAmzTargetUpdateTaskExecutionOrStr

__all__ = [
    "AccessTier",
    "AccessTierDescribeLocationAzureBlobResponse",
    "AccessTierDescribeLocationAzureBlobResponseOrStr",
    "AccessTierOrStr",
    "Action",
    "ActionOrStr",
    "Atime",
    "AtimeOrStr",
    "AuthenticationType",
    "AuthenticationTypeAwsDataSyncLocationHdfApi",
    "AuthenticationTypeAwsDataSyncLocationHdfApiOrStr",
    "AuthenticationTypeAwsDataSyncLocationSmbApi",
    "AuthenticationTypeAwsDataSyncLocationSmbApiOrStr",
    "AuthenticationTypeDescribeLocationAzureBlobResponse",
    "AuthenticationTypeDescribeLocationAzureBlobResponseOrStr",
    "AuthenticationTypeDescribeLocationSmbResponse",
    "AuthenticationTypeDescribeLocationSmbResponseOrStr",
    "AuthenticationTypeOrStr",
    "BlobType",
    "BlobTypeDescribeLocationAzureBlobResponse",
    "BlobTypeDescribeLocationAzureBlobResponseOrStr",
    "BlobTypeOrStr",
    "DataTransferProtection",
    "DataTransferProtectionOrStr",
    "DisabledBy",
    "DisabledByOrStr",
    "EndpointType",
    "EndpointTypeOrStr",
    "FilterType",
    "FilterTypeOrStr",
    "Format",
    "FormatOrStr",
    "Gid",
    "GidOrStr",
    "InTransitEncryption",
    "InTransitEncryptionDescribeLocationEfsResponse",
    "InTransitEncryptionDescribeLocationEfsResponseOrStr",
    "InTransitEncryptionOrStr",
    "LogLevel",
    "LogLevelOrStr",
    "Mtime",
    "MtimeOrStr",
    "Name",
    "NameAwsDataSyncOperationsApi",
    "NameAwsDataSyncOperationsApiOrStr",
    "NameOrStr",
    "ObjectMetadata",
    "ObjectMetadataOrStr",
    "ObjectTags",
    "ObjectTagsOrStr",
    "ObjectVersionIds",
    "ObjectVersionIdsOrStr",
    "Operator",
    "OperatorOrStr",
    "OutputType",
    "OutputTypeOrStr",
    "OverwriteMode",
    "OverwriteModeOrStr",
    "PosixPermissions",
    "PosixPermissionsOrStr",
    "PrepareStatus",
    "PrepareStatusOrStr",
    "PreserveDeletedFiles",
    "PreserveDeletedFilesOrStr",
    "PreserveDevices",
    "PreserveDevicesOrStr",
    "ReportLevel",
    "ReportLevelOrStr",
    "ReportLevelReportOverride",
    "ReportLevelReportOverrideOrStr",
    "ReportLevelTaskReportConfig",
    "ReportLevelTaskReportConfigOrStr",
    "RpcProtection",
    "RpcProtectionOrStr",
    "S3StorageClass",
    "S3StorageClassAwsDataSyncOperationsApi",
    "S3StorageClassAwsDataSyncOperationsApiOrStr",
    "S3StorageClassOrStr",
    "S3StorageClassUpdateLocationS3Request",
    "S3StorageClassUpdateLocationS3RequestOrStr",
    "SecurityDescriptorCopyFlags",
    "SecurityDescriptorCopyFlagsOrStr",
    "ServerProtocol",
    "ServerProtocolDescribeLocationObjectStorageResponse",
    "ServerProtocolDescribeLocationObjectStorageResponseOrStr",
    "ServerProtocolOrStr",
    "ServerProtocolUpdateLocationObjectStorageRequest",
    "ServerProtocolUpdateLocationObjectStorageRequestOrStr",
    "Status",
    "StatusAwsDataSyncAmazonDatasyncRestApiApi",
    "StatusAwsDataSyncAmazonDatasyncRestApiApiOrStr",
    "StatusAwsDataSyncTaskExecutionApi",
    "StatusAwsDataSyncTaskExecutionApiOrStr",
    "StatusDescribeAgentResponse",
    "StatusDescribeAgentResponseOrStr",
    "StatusDescribeTaskResponse",
    "StatusDescribeTaskResponseOrStr",
    "StatusOrStr",
    "StatusReportResult",
    "StatusReportResultOrStr",
    "StatusTaskExecutionListEntry",
    "StatusTaskExecutionListEntryOrStr",
    "StatusTaskListEntry",
    "StatusTaskListEntryOrStr",
    "TaskMode",
    "TaskModeOrStr",
    "TaskModeVariantXvirzk",
    "TaskModeVariantXvirzkOrStr",
    "TaskQueueing",
    "TaskQueueingOrStr",
    "TransferMode",
    "TransferModeOrStr",
    "TransferStatus",
    "TransferStatusOrStr",
    "Uid",
    "UidOrStr",
    "VerifyMode",
    "VerifyModeOrStr",
    "VerifyStatus",
    "VerifyStatusOrStr",
    "Version",
    "VersionOrStr",
    "VersionSmbMountOptions",
    "VersionSmbMountOptionsOrStr",
    "XAmzTarget",
    "XAmzTargetAwsDataSyncAmazonDatasyncRestApiApi",
    "XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr",
    "XAmzTargetAwsDataSyncLocationAzureBlobApi",
    "XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr",
    "XAmzTargetAwsDataSyncLocationEfApi",
    "XAmzTargetAwsDataSyncLocationEfApiOrStr",
    "XAmzTargetAwsDataSyncLocationFsxLustreApi",
    "XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr",
    "XAmzTargetAwsDataSyncLocationFsxOntapApi",
    "XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr",
    "XAmzTargetAwsDataSyncLocationFsxOpenZfApi",
    "XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr",
    "XAmzTargetAwsDataSyncLocationFsxWindowApi",
    "XAmzTargetAwsDataSyncLocationFsxWindowApiOrStr",
    "XAmzTargetAwsDataSyncLocationHdfApi",
    "XAmzTargetAwsDataSyncLocationHdfApiOrStr",
    "XAmzTargetAwsDataSyncLocationNfApi",
    "XAmzTargetAwsDataSyncLocationNfApiOrStr",
    "XAmzTargetAwsDataSyncLocationObjectStorageApi",
    "XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr",
    "XAmzTargetAwsDataSyncLocationSmbApi",
    "XAmzTargetAwsDataSyncLocationSmbApiOrStr",
    "XAmzTargetAwsDataSyncOperationsApi",
    "XAmzTargetAwsDataSyncOperationsApiOrStr",
    "XAmzTargetAwsDataSyncTaskExecutionApi",
    "XAmzTargetAwsDataSyncTaskExecutionApiOrStr",
    "XAmzTargetCreateAgent",
    "XAmzTargetCreateAgentOrStr",
    "XAmzTargetCreateLocationS3",
    "XAmzTargetCreateLocationS3OrStr",
    "XAmzTargetCreateTask",
    "XAmzTargetCreateTaskOrStr",
    "XAmzTargetDeleteAgent",
    "XAmzTargetDeleteAgentOrStr",
    "XAmzTargetDeleteLocation",
    "XAmzTargetDeleteLocationOrStr",
    "XAmzTargetDeleteTask",
    "XAmzTargetDeleteTaskOrStr",
    "XAmzTargetDescribeAgent",
    "XAmzTargetDescribeAgentOrStr",
    "XAmzTargetDescribeLocationAzureBlob",
    "XAmzTargetDescribeLocationAzureBlobOrStr",
    "XAmzTargetDescribeLocationEfs",
    "XAmzTargetDescribeLocationEfsOrStr",
    "XAmzTargetDescribeLocationFsxLustre",
    "XAmzTargetDescribeLocationFsxLustreOrStr",
    "XAmzTargetDescribeLocationFsxOntap",
    "XAmzTargetDescribeLocationFsxOntapOrStr",
    "XAmzTargetDescribeLocationFsxOpenZfs",
    "XAmzTargetDescribeLocationFsxOpenZfsOrStr",
    "XAmzTargetDescribeLocationFsxWindows",
    "XAmzTargetDescribeLocationFsxWindowsOrStr",
    "XAmzTargetDescribeLocationHdfs",
    "XAmzTargetDescribeLocationHdfsOrStr",
    "XAmzTargetDescribeLocationNfs",
    "XAmzTargetDescribeLocationNfsOrStr",
    "XAmzTargetDescribeLocationObjectStorage",
    "XAmzTargetDescribeLocationObjectStorageOrStr",
    "XAmzTargetDescribeLocationSmb",
    "XAmzTargetDescribeLocationSmbOrStr",
    "XAmzTargetDescribeTask",
    "XAmzTargetDescribeTaskExecution",
    "XAmzTargetDescribeTaskExecutionOrStr",
    "XAmzTargetDescribeTaskOrStr",
    "XAmzTargetListAgents",
    "XAmzTargetListAgentsOrStr",
    "XAmzTargetListLocations",
    "XAmzTargetListLocationsOrStr",
    "XAmzTargetListTagsForResource",
    "XAmzTargetListTagsForResourceOrStr",
    "XAmzTargetListTaskExecutions",
    "XAmzTargetListTaskExecutionsOrStr",
    "XAmzTargetListTasks",
    "XAmzTargetListTasksOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetStartTaskExecution",
    "XAmzTargetStartTaskExecutionOrStr",
    "XAmzTargetTagResource",
    "XAmzTargetTagResourceOrStr",
    "XAmzTargetUntagResource",
    "XAmzTargetUntagResourceOrStr",
    "XAmzTargetUpdateAgent",
    "XAmzTargetUpdateAgentOrStr",
    "XAmzTargetUpdateLocationAzureBlob",
    "XAmzTargetUpdateLocationAzureBlobOrStr",
    "XAmzTargetUpdateLocationEfs",
    "XAmzTargetUpdateLocationEfsOrStr",
    "XAmzTargetUpdateLocationFsxLustre",
    "XAmzTargetUpdateLocationFsxLustreOrStr",
    "XAmzTargetUpdateLocationFsxOntap",
    "XAmzTargetUpdateLocationFsxOntapOrStr",
    "XAmzTargetUpdateLocationFsxOpenZfs",
    "XAmzTargetUpdateLocationFsxOpenZfsOrStr",
    "XAmzTargetUpdateLocationFsxWindows",
    "XAmzTargetUpdateLocationFsxWindowsOrStr",
    "XAmzTargetUpdateLocationHdfs",
    "XAmzTargetUpdateLocationHdfsOrStr",
    "XAmzTargetUpdateLocationNfs",
    "XAmzTargetUpdateLocationNfsOrStr",
    "XAmzTargetUpdateLocationObjectStorage",
    "XAmzTargetUpdateLocationObjectStorageOrStr",
    "XAmzTargetUpdateLocationS3",
    "XAmzTargetUpdateLocationS3OrStr",
    "XAmzTargetUpdateLocationSmb",
    "XAmzTargetUpdateLocationSmbOrStr",
    "XAmzTargetUpdateTask",
    "XAmzTargetUpdateTaskExecution",
    "XAmzTargetUpdateTaskExecutionOrStr",
    "XAmzTargetUpdateTaskOrStr",
]
