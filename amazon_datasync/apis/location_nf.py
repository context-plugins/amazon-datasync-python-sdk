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
from ..errors.create_location_nfs_error import CreateLocationNfsErrorBody, create_location_nfs_error_mapper
from ..errors.describe_location_nfs_error import DescribeLocationNfsErrorBody, describe_location_nfs_error_mapper
from ..errors.update_location_nfs_error import UpdateLocationNfsErrorBody, update_location_nfs_error_mapper
from ..models.enums.x_amz_target_aws_data_sync_location_nf_api import XAmzTargetAwsDataSyncLocationNfApiOrStr
from ..models.enums.x_amz_target_describe_location_nfs import XAmzTargetDescribeLocationNfsOrStr
from ..models.enums.x_amz_target_update_location_nfs import XAmzTargetUpdateLocationNfsOrStr
from ..server.server import Server


class LocationNf:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocationNfWithRawResponse(client, server, auth)

    def create_location_nfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationNfApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for a Network File System (NFS) file server. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses NFS file servers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_location_nfs(x_amz_target, request_options=request_options))

    def describe_location_nfs(
        self, x_amz_target: XAmzTargetDescribeLocationNfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides details about how an DataSync transfer location for a Network File System (NFS) file server is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_location_nfs(x_amz_target, request_options=request_options))

    def update_location_nfs(
        self, x_amz_target: XAmzTargetUpdateLocationNfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the following configuration parameters of the Network File System (NFS) transfer location that
        you're using with DataSync. For more information, see Configuring transfers with an NFS file server.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_location_nfs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LocationNfWithRawResponse:
        return self._with_raw_response


class AsyncLocationNf:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocationNfWithRawResponse(client, server, auth)

    async def create_location_nfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationNfApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for a Network File System (NFS) file server. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses NFS file servers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_location_nfs(x_amz_target, request_options=request_options))

    async def describe_location_nfs(
        self,
        x_amz_target: XAmzTargetDescribeLocationNfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for a Network File System (NFS) file server is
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
            await self._with_raw_response.describe_location_nfs(x_amz_target, request_options=request_options)
        )

    async def update_location_nfs(
        self,
        x_amz_target: XAmzTargetUpdateLocationNfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the Network File System (NFS) transfer location that
        you're using with DataSync. For more information, see Configuring transfers with an NFS file server.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_location_nfs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLocationNfWithRawResponse:
        return self._with_raw_response


class LocationNfWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_location_nfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationNfApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationNfsErrorBody]:
        """Creates a transfer location for a Network File System (NFS) file server. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses NFS file servers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationNfs"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationNfApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_location_nfs_error_mapper,
            request_options=request_options,
        )

    def describe_location_nfs(
        self, x_amz_target: XAmzTargetDescribeLocationNfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLocationNfsErrorBody]:
        """Provides details about how an DataSync transfer location for a Network File System (NFS) file server is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationNfs"),
            headers=[
                param[XAmzTargetDescribeLocationNfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_location_nfs_error_mapper,
            request_options=request_options,
        )

    def update_location_nfs(
        self, x_amz_target: XAmzTargetUpdateLocationNfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateLocationNfsErrorBody]:
        """Modifies the following configuration parameters of the Network File System (NFS) transfer location that
        you're using with DataSync. For more information, see Configuring transfers with an NFS file server.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationNfs"),
            headers=[
                param[XAmzTargetUpdateLocationNfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_location_nfs_error_mapper,
            request_options=request_options,
        )


class AsyncLocationNfWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_location_nfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationNfApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationNfsErrorBody]:
        """Creates a transfer location for a Network File System (NFS) file server. DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses NFS file servers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationNfs"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationNfApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_location_nfs_error_mapper,
            request_options=request_options,
        )

    async def describe_location_nfs(
        self,
        x_amz_target: XAmzTargetDescribeLocationNfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationNfsErrorBody]:
        """Provides details about how an DataSync transfer location for a Network File System (NFS) file server is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationNfs"),
            headers=[
                param[XAmzTargetDescribeLocationNfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_location_nfs_error_mapper,
            request_options=request_options,
        )

    async def update_location_nfs(
        self,
        x_amz_target: XAmzTargetUpdateLocationNfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationNfsErrorBody]:
        """Modifies the following configuration parameters of the Network File System (NFS) transfer location that
        you're using with DataSync. For more information, see Configuring transfers with an NFS file server.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationNfs"),
            headers=[
                param[XAmzTargetUpdateLocationNfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_location_nfs_error_mapper,
            request_options=request_options,
        )
