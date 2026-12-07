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
from ..errors.create_location_object_storage_error import (
    CreateLocationObjectStorageErrorBody,
    create_location_object_storage_error_mapper,
)
from ..errors.describe_location_object_storage_error import (
    DescribeLocationObjectStorageErrorBody,
    describe_location_object_storage_error_mapper,
)
from ..errors.update_location_object_storage_error import (
    UpdateLocationObjectStorageErrorBody,
    update_location_object_storage_error_mapper,
)
from ..models.enums.x_amz_target_aws_data_sync_location_object_storage_api import (
    XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr,
)
from ..models.enums.x_amz_target_describe_location_object_storage import XAmzTargetDescribeLocationObjectStorageOrStr
from ..models.enums.x_amz_target_update_location_object_storage import XAmzTargetUpdateLocationObjectStorageOrStr
from ..server.server import Server


class LocationObjectStorage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocationObjectStorageWithRawResponse(client, server, auth)

    def create_location_object_storage(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for an object storage system. DataSync can use this location as a source or
        destination for transferring data. You can make transfers with or without a DataSync agent. Before you begin,
        make sure that you understand the prerequisites for DataSync to work with object storage systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_location_object_storage(x_amz_target, request_options=request_options)
        )

    def describe_location_object_storage(
        self,
        x_amz_target: XAmzTargetDescribeLocationObjectStorageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for an object storage system is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_location_object_storage(x_amz_target, request_options=request_options)
        )

    def update_location_object_storage(
        self,
        x_amz_target: XAmzTargetUpdateLocationObjectStorageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the object storage transfer location that you're using
        with DataSync. For more information, see Configuring DataSync transfers with an object storage system.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_location_object_storage(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LocationObjectStorageWithRawResponse:
        return self._with_raw_response


class AsyncLocationObjectStorage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocationObjectStorageWithRawResponse(client, server, auth)

    async def create_location_object_storage(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for an object storage system. DataSync can use this location as a source or
        destination for transferring data. You can make transfers with or without a DataSync agent. Before you begin,
        make sure that you understand the prerequisites for DataSync to work with object storage systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_location_object_storage(x_amz_target, request_options=request_options)
        )

    async def describe_location_object_storage(
        self,
        x_amz_target: XAmzTargetDescribeLocationObjectStorageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for an object storage system is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_location_object_storage(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_location_object_storage(
        self,
        x_amz_target: XAmzTargetUpdateLocationObjectStorageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the object storage transfer location that you're using
        with DataSync. For more information, see Configuring DataSync transfers with an object storage system.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_location_object_storage(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLocationObjectStorageWithRawResponse:
        return self._with_raw_response


class LocationObjectStorageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_location_object_storage(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationObjectStorageErrorBody]:
        """Creates a transfer location for an object storage system. DataSync can use this location as a source or
        destination for transferring data. You can make transfers with or without a DataSync agent. Before you begin,
        make sure that you understand the prerequisites for DataSync to work with object storage systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationObjectStorage"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_location_object_storage_error_mapper,
            request_options=request_options,
        )

    def describe_location_object_storage(
        self,
        x_amz_target: XAmzTargetDescribeLocationObjectStorageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationObjectStorageErrorBody]:
        """Provides details about how an DataSync transfer location for an object storage system is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationObjectStorage"),
            headers=[
                param[XAmzTargetDescribeLocationObjectStorageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_location_object_storage_error_mapper,
            request_options=request_options,
        )

    def update_location_object_storage(
        self,
        x_amz_target: XAmzTargetUpdateLocationObjectStorageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationObjectStorageErrorBody]:
        """Modifies the following configuration parameters of the object storage transfer location that you're using
        with DataSync. For more information, see Configuring DataSync transfers with an object storage system.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationObjectStorage"),
            headers=[
                param[XAmzTargetUpdateLocationObjectStorageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_location_object_storage_error_mapper,
            request_options=request_options,
        )


class AsyncLocationObjectStorageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_location_object_storage(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationObjectStorageErrorBody]:
        """Creates a transfer location for an object storage system. DataSync can use this location as a source or
        destination for transferring data. You can make transfers with or without a DataSync agent. Before you begin,
        make sure that you understand the prerequisites for DataSync to work with object storage systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationObjectStorage"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationObjectStorageApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_location_object_storage_error_mapper,
            request_options=request_options,
        )

    async def describe_location_object_storage(
        self,
        x_amz_target: XAmzTargetDescribeLocationObjectStorageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationObjectStorageErrorBody]:
        """Provides details about how an DataSync transfer location for an object storage system is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationObjectStorage"),
            headers=[
                param[XAmzTargetDescribeLocationObjectStorageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_location_object_storage_error_mapper,
            request_options=request_options,
        )

    async def update_location_object_storage(
        self,
        x_amz_target: XAmzTargetUpdateLocationObjectStorageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationObjectStorageErrorBody]:
        """Modifies the following configuration parameters of the object storage transfer location that you're using
        with DataSync. For more information, see Configuring DataSync transfers with an object storage system.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationObjectStorage"),
            headers=[
                param[XAmzTargetUpdateLocationObjectStorageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_location_object_storage_error_mapper,
            request_options=request_options,
        )
