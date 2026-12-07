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
from ..errors.create_location_smb_error import CreateLocationSmbErrorBody, create_location_smb_error_mapper
from ..errors.describe_location_smb_error import DescribeLocationSmbErrorBody, describe_location_smb_error_mapper
from ..errors.update_location_smb_error import UpdateLocationSmbErrorBody, update_location_smb_error_mapper
from ..models.enums.x_amz_target_aws_data_sync_location_smb_api import XAmzTargetAwsDataSyncLocationSmbApiOrStr
from ..models.enums.x_amz_target_describe_location_smb import XAmzTargetDescribeLocationSmbOrStr
from ..models.enums.x_amz_target_update_location_smb import XAmzTargetUpdateLocationSmbOrStr
from ..server.server import Server


class LocationSmb:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocationSmbWithRawResponse(client, server, auth)

    def create_location_smb(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationSmbApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for a Server Message Block (SMB) file server. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses SMB file servers. For more information, see Providing DataSync access to SMB file servers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_location_smb(x_amz_target, request_options=request_options))

    def describe_location_smb(
        self, x_amz_target: XAmzTargetDescribeLocationSmbOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides details about how an DataSync transfer location for a Server Message Block (SMB) file server is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_location_smb(x_amz_target, request_options=request_options))

    def update_location_smb(
        self, x_amz_target: XAmzTargetUpdateLocationSmbOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the following configuration parameters of the Server Message Block (SMB) transfer location that
        you're using with DataSync. For more information, see Configuring DataSync transfers with an SMB file server.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_location_smb(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LocationSmbWithRawResponse:
        return self._with_raw_response


class AsyncLocationSmb:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocationSmbWithRawResponse(client, server, auth)

    async def create_location_smb(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationSmbApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for a Server Message Block (SMB) file server. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses SMB file servers. For more information, see Providing DataSync access to SMB file servers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_location_smb(x_amz_target, request_options=request_options))

    async def describe_location_smb(
        self,
        x_amz_target: XAmzTargetDescribeLocationSmbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for a Server Message Block (SMB) file server is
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
            await self._with_raw_response.describe_location_smb(x_amz_target, request_options=request_options)
        )

    async def update_location_smb(
        self,
        x_amz_target: XAmzTargetUpdateLocationSmbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the Server Message Block (SMB) transfer location that
        you're using with DataSync. For more information, see Configuring DataSync transfers with an SMB file server.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_location_smb(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLocationSmbWithRawResponse:
        return self._with_raw_response


class LocationSmbWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_location_smb(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationSmbApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationSmbErrorBody]:
        """Creates a transfer location for a Server Message Block (SMB) file server. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses SMB file servers. For more information, see Providing DataSync access to SMB file servers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationSmb"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationSmbApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_location_smb_error_mapper,
            request_options=request_options,
        )

    def describe_location_smb(
        self, x_amz_target: XAmzTargetDescribeLocationSmbOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLocationSmbErrorBody]:
        """Provides details about how an DataSync transfer location for a Server Message Block (SMB) file server is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationSmb"),
            headers=[
                param[XAmzTargetDescribeLocationSmbOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_location_smb_error_mapper,
            request_options=request_options,
        )

    def update_location_smb(
        self, x_amz_target: XAmzTargetUpdateLocationSmbOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateLocationSmbErrorBody]:
        """Modifies the following configuration parameters of the Server Message Block (SMB) transfer location that
        you're using with DataSync. For more information, see Configuring DataSync transfers with an SMB file server.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationSmb"),
            headers=[
                param[XAmzTargetUpdateLocationSmbOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_location_smb_error_mapper,
            request_options=request_options,
        )


class AsyncLocationSmbWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_location_smb(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationSmbApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationSmbErrorBody]:
        """Creates a transfer location for a Server Message Block (SMB) file server. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses SMB file servers. For more information, see Providing DataSync access to SMB file servers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationSmb"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationSmbApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_location_smb_error_mapper,
            request_options=request_options,
        )

    async def describe_location_smb(
        self,
        x_amz_target: XAmzTargetDescribeLocationSmbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationSmbErrorBody]:
        """Provides details about how an DataSync transfer location for a Server Message Block (SMB) file server is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationSmb"),
            headers=[
                param[XAmzTargetDescribeLocationSmbOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_location_smb_error_mapper,
            request_options=request_options,
        )

    async def update_location_smb(
        self,
        x_amz_target: XAmzTargetUpdateLocationSmbOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationSmbErrorBody]:
        """Modifies the following configuration parameters of the Server Message Block (SMB) transfer location that
        you're using with DataSync. For more information, see Configuring DataSync transfers with an SMB file server.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationSmb"),
            headers=[
                param[XAmzTargetUpdateLocationSmbOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_location_smb_error_mapper,
            request_options=request_options,
        )
