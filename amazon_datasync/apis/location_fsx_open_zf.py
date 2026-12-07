from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_location_fsx_open_zfs_error import (
    CreateLocationFsxOpenZfsErrorBody,
    create_location_fsx_open_zfs_error_mapper,
)
from ..errors.describe_location_fsx_open_zfs_error import (
    DescribeLocationFsxOpenZfsErrorBody,
    describe_location_fsx_open_zfs_error_mapper,
)
from ..errors.update_location_fsx_open_zfs_error import (
    UpdateLocationFsxOpenZfsErrorBody,
    update_location_fsx_open_zfs_error_mapper,
)
from ..models.enums.x_amz_target_aws_data_sync_location_fsx_open_zf_api import (
    XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr,
)
from ..models.enums.x_amz_target_describe_location_fsx_open_zfs import XAmzTargetDescribeLocationFsxOpenZfsOrStr
from ..models.enums.x_amz_target_update_location_fsx_open_zfs import XAmzTargetUpdateLocationFsxOpenZfsOrStr
from ..server.server import Server


class LocationFsxOpenZf:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocationFsxOpenZfWithRawResponse(client, server, auth)

    def create_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for an Amazon FSx for OpenZFS file system. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for OpenZFS file systems. Request parameters related to SMB aren't supported with the
        CreateLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_location_fsx_open_zfs(x_amz_target, request_options=request_options)
        )

    def describe_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxOpenZfsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for an Amazon FSx for OpenZFS file system is
        configured. Response elements related to SMB aren't supported with the DescribeLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_location_fsx_open_zfs(x_amz_target, request_options=request_options)
        )

    def update_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxOpenZfsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the Amazon FSx for OpenZFS transfer location that you're
        using with DataSync. For more information, see Configuring DataSync transfers with FSx for OpenZFS. Request
        parameters related to SMB aren't supported with the UpdateLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_location_fsx_open_zfs(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LocationFsxOpenZfWithRawResponse:
        return self._with_raw_response


class AsyncLocationFsxOpenZf:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocationFsxOpenZfWithRawResponse(client, server, auth)

    async def create_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for an Amazon FSx for OpenZFS file system. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for OpenZFS file systems. Request parameters related to SMB aren't supported with the
        CreateLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_location_fsx_open_zfs(x_amz_target, request_options=request_options)
        )

    async def describe_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxOpenZfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for an Amazon FSx for OpenZFS file system is
        configured. Response elements related to SMB aren't supported with the DescribeLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_location_fsx_open_zfs(x_amz_target, request_options=request_options)
        )

    async def update_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxOpenZfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the Amazon FSx for OpenZFS transfer location that you're
        using with DataSync. For more information, see Configuring DataSync transfers with FSx for OpenZFS. Request
        parameters related to SMB aren't supported with the UpdateLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_location_fsx_open_zfs(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLocationFsxOpenZfWithRawResponse:
        return self._with_raw_response


class LocationFsxOpenZfWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationFsxOpenZfsErrorBody]:
        """Creates a transfer location for an Amazon FSx for OpenZFS file system. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for OpenZFS file systems. Request parameters related to SMB aren't supported with the
        CreateLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationFsxOpenZfs"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_location_fsx_open_zfs_error_mapper,
            request_options=request_options,
        )

    def describe_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxOpenZfsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationFsxOpenZfsErrorBody]:
        """Provides details about how an DataSync transfer location for an Amazon FSx for OpenZFS file system is
        configured. Response elements related to SMB aren't supported with the DescribeLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationFsxOpenZfs"),
            headers=[
                param[XAmzTargetDescribeLocationFsxOpenZfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_location_fsx_open_zfs_error_mapper,
            request_options=request_options,
        )

    def update_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxOpenZfsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationFsxOpenZfsErrorBody]:
        """Modifies the following configuration parameters of the Amazon FSx for OpenZFS transfer location that you're
        using with DataSync. For more information, see Configuring DataSync transfers with FSx for OpenZFS. Request
        parameters related to SMB aren't supported with the UpdateLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationFsxOpenZfs"),
            headers=[
                param[XAmzTargetUpdateLocationFsxOpenZfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_location_fsx_open_zfs_error_mapper,
            request_options=request_options,
        )


class AsyncLocationFsxOpenZfWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationFsxOpenZfsErrorBody]:
        """Creates a transfer location for an Amazon FSx for OpenZFS file system. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for OpenZFS file systems. Request parameters related to SMB aren't supported with the
        CreateLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationFsxOpenZfs"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationFsxOpenZfApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_location_fsx_open_zfs_error_mapper,
            request_options=request_options,
        )

    async def describe_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxOpenZfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationFsxOpenZfsErrorBody]:
        """Provides details about how an DataSync transfer location for an Amazon FSx for OpenZFS file system is
        configured. Response elements related to SMB aren't supported with the DescribeLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationFsxOpenZfs"),
            headers=[
                param[XAmzTargetDescribeLocationFsxOpenZfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_location_fsx_open_zfs_error_mapper,
            request_options=request_options,
        )

    async def update_location_fsx_open_zfs(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxOpenZfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationFsxOpenZfsErrorBody]:
        """Modifies the following configuration parameters of the Amazon FSx for OpenZFS transfer location that you're
        using with DataSync. For more information, see Configuring DataSync transfers with FSx for OpenZFS. Request
        parameters related to SMB aren't supported with the UpdateLocationFsxOpenZfs operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationFsxOpenZfs"),
            headers=[
                param[XAmzTargetUpdateLocationFsxOpenZfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_location_fsx_open_zfs_error_mapper,
            request_options=request_options,
        )
