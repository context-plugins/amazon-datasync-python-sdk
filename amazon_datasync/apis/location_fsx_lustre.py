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
from ..errors.create_location_fsx_lustre_error import (
    CreateLocationFsxLustreErrorBody,
    create_location_fsx_lustre_error_mapper,
)
from ..errors.describe_location_fsx_lustre_error import (
    DescribeLocationFsxLustreErrorBody,
    describe_location_fsx_lustre_error_mapper,
)
from ..errors.update_location_fsx_lustre_error import (
    UpdateLocationFsxLustreErrorBody,
    update_location_fsx_lustre_error_mapper,
)
from ..models.enums.x_amz_target_aws_data_sync_location_fsx_lustre_api import (
    XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr,
)
from ..models.enums.x_amz_target_describe_location_fsx_lustre import XAmzTargetDescribeLocationFsxLustreOrStr
from ..models.enums.x_amz_target_update_location_fsx_lustre import XAmzTargetUpdateLocationFsxLustreOrStr
from ..server.server import Server


class LocationFsxLustre:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocationFsxLustreWithRawResponse(client, server, auth)

    def create_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for an Amazon FSx for Lustre file system. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for Lustre file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_location_fsx_lustre(x_amz_target, request_options=request_options))

    def describe_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxLustreOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for an Amazon FSx for Lustre file system is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_location_fsx_lustre(x_amz_target, request_options=request_options)
        )

    def update_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxLustreOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the Amazon FSx for Lustre transfer location that you're
        using with DataSync. For more information, see Configuring DataSync transfers with FSx for Lustre.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_location_fsx_lustre(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LocationFsxLustreWithRawResponse:
        return self._with_raw_response


class AsyncLocationFsxLustre:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocationFsxLustreWithRawResponse(client, server, auth)

    async def create_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for an Amazon FSx for Lustre file system. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for Lustre file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_location_fsx_lustre(x_amz_target, request_options=request_options)
        )

    async def describe_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxLustreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for an Amazon FSx for Lustre file system is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_location_fsx_lustre(x_amz_target, request_options=request_options)
        )

    async def update_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxLustreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the Amazon FSx for Lustre transfer location that you're
        using with DataSync. For more information, see Configuring DataSync transfers with FSx for Lustre.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_location_fsx_lustre(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLocationFsxLustreWithRawResponse:
        return self._with_raw_response


class LocationFsxLustreWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationFsxLustreErrorBody]:
        """Creates a transfer location for an Amazon FSx for Lustre file system. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for Lustre file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationFsxLustre"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_location_fsx_lustre_error_mapper,
            request_options=request_options,
        )

    def describe_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxLustreOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationFsxLustreErrorBody]:
        """Provides details about how an DataSync transfer location for an Amazon FSx for Lustre file system is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationFsxLustre"),
            headers=[
                param[XAmzTargetDescribeLocationFsxLustreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_location_fsx_lustre_error_mapper,
            request_options=request_options,
        )

    def update_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxLustreOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationFsxLustreErrorBody]:
        """Modifies the following configuration parameters of the Amazon FSx for Lustre transfer location that you're
        using with DataSync. For more information, see Configuring DataSync transfers with FSx for Lustre.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationFsxLustre"),
            headers=[
                param[XAmzTargetUpdateLocationFsxLustreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_location_fsx_lustre_error_mapper,
            request_options=request_options,
        )


class AsyncLocationFsxLustreWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationFsxLustreErrorBody]:
        """Creates a transfer location for an Amazon FSx for Lustre file system. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for Lustre file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationFsxLustre"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationFsxLustreApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_location_fsx_lustre_error_mapper,
            request_options=request_options,
        )

    async def describe_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxLustreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationFsxLustreErrorBody]:
        """Provides details about how an DataSync transfer location for an Amazon FSx for Lustre file system is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationFsxLustre"),
            headers=[
                param[XAmzTargetDescribeLocationFsxLustreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_location_fsx_lustre_error_mapper,
            request_options=request_options,
        )

    async def update_location_fsx_lustre(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxLustreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationFsxLustreErrorBody]:
        """Modifies the following configuration parameters of the Amazon FSx for Lustre transfer location that you're
        using with DataSync. For more information, see Configuring DataSync transfers with FSx for Lustre.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationFsxLustre"),
            headers=[
                param[XAmzTargetUpdateLocationFsxLustreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_location_fsx_lustre_error_mapper,
            request_options=request_options,
        )
