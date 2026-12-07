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
from ..errors.create_location_efs_error import CreateLocationEfsErrorBody, create_location_efs_error_mapper
from ..errors.describe_location_efs_error import DescribeLocationEfsErrorBody, describe_location_efs_error_mapper
from ..errors.update_location_efs_error import UpdateLocationEfsErrorBody, update_location_efs_error_mapper
from ..models.enums.x_amz_target_aws_data_sync_location_ef_api import XAmzTargetAwsDataSyncLocationEfApiOrStr
from ..models.enums.x_amz_target_describe_location_efs import XAmzTargetDescribeLocationEfsOrStr
from ..models.enums.x_amz_target_update_location_efs import XAmzTargetUpdateLocationEfsOrStr
from ..server.server import Server


class LocationEf:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocationEfWithRawResponse(client, server, auth)

    def create_location_efs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationEfApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for an Amazon EFS file system. DataSync can use this location as a source or
        destination for transferring data. Before you begin, make sure that you understand how DataSync accesses Amazon
        EFS file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_location_efs(x_amz_target, request_options=request_options))

    def describe_location_efs(
        self, x_amz_target: XAmzTargetDescribeLocationEfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides details about how an DataSync transfer location for an Amazon EFS file system is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_location_efs(x_amz_target, request_options=request_options))

    def update_location_efs(
        self, x_amz_target: XAmzTargetUpdateLocationEfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the following configuration parameters of the Amazon EFS transfer location that you're using with
        DataSync. For more information, see Configuring DataSync transfers with Amazon EFS.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_location_efs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LocationEfWithRawResponse:
        return self._with_raw_response


class AsyncLocationEf:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocationEfWithRawResponse(client, server, auth)

    async def create_location_efs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationEfApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for an Amazon EFS file system. DataSync can use this location as a source or
        destination for transferring data. Before you begin, make sure that you understand how DataSync accesses Amazon
        EFS file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_location_efs(x_amz_target, request_options=request_options))

    async def describe_location_efs(
        self,
        x_amz_target: XAmzTargetDescribeLocationEfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for an Amazon EFS file system is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_location_efs(x_amz_target, request_options=request_options)
        )

    async def update_location_efs(
        self,
        x_amz_target: XAmzTargetUpdateLocationEfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the Amazon EFS transfer location that you're using with
        DataSync. For more information, see Configuring DataSync transfers with Amazon EFS.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_location_efs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLocationEfWithRawResponse:
        return self._with_raw_response


class LocationEfWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_location_efs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationEfApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationEfsErrorBody]:
        """Creates a transfer location for an Amazon EFS file system. DataSync can use this location as a source or
        destination for transferring data. Before you begin, make sure that you understand how DataSync accesses Amazon
        EFS file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationEfs"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationEfApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_location_efs_error_mapper,
            request_options=request_options,
        )

    def describe_location_efs(
        self, x_amz_target: XAmzTargetDescribeLocationEfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLocationEfsErrorBody]:
        """Provides details about how an DataSync transfer location for an Amazon EFS file system is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationEfs"),
            headers=[
                param[XAmzTargetDescribeLocationEfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_location_efs_error_mapper,
            request_options=request_options,
        )

    def update_location_efs(
        self, x_amz_target: XAmzTargetUpdateLocationEfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateLocationEfsErrorBody]:
        """Modifies the following configuration parameters of the Amazon EFS transfer location that you're using with
        DataSync. For more information, see Configuring DataSync transfers with Amazon EFS.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationEfs"),
            headers=[
                param[XAmzTargetUpdateLocationEfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_location_efs_error_mapper,
            request_options=request_options,
        )


class AsyncLocationEfWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_location_efs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationEfApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationEfsErrorBody]:
        """Creates a transfer location for an Amazon EFS file system. DataSync can use this location as a source or
        destination for transferring data. Before you begin, make sure that you understand how DataSync accesses Amazon
        EFS file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationEfs"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationEfApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_location_efs_error_mapper,
            request_options=request_options,
        )

    async def describe_location_efs(
        self,
        x_amz_target: XAmzTargetDescribeLocationEfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationEfsErrorBody]:
        """Provides details about how an DataSync transfer location for an Amazon EFS file system is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationEfs"),
            headers=[
                param[XAmzTargetDescribeLocationEfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_location_efs_error_mapper,
            request_options=request_options,
        )

    async def update_location_efs(
        self,
        x_amz_target: XAmzTargetUpdateLocationEfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationEfsErrorBody]:
        """Modifies the following configuration parameters of the Amazon EFS transfer location that you're using with
        DataSync. For more information, see Configuring DataSync transfers with Amazon EFS.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationEfs"),
            headers=[
                param[XAmzTargetUpdateLocationEfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_location_efs_error_mapper,
            request_options=request_options,
        )
