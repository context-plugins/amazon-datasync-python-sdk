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
from ..errors.create_location_hdfs_error import CreateLocationHdfsErrorBody, create_location_hdfs_error_mapper
from ..errors.describe_location_hdfs_error import DescribeLocationHdfsErrorBody, describe_location_hdfs_error_mapper
from ..errors.update_location_hdfs_error import UpdateLocationHdfsErrorBody, update_location_hdfs_error_mapper
from ..models.enums.x_amz_target_aws_data_sync_location_hdf_api import XAmzTargetAwsDataSyncLocationHdfApiOrStr
from ..models.enums.x_amz_target_describe_location_hdfs import XAmzTargetDescribeLocationHdfsOrStr
from ..models.enums.x_amz_target_update_location_hdfs import XAmzTargetUpdateLocationHdfsOrStr
from ..server.server import Server


class LocationHdf:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocationHdfWithRawResponse(client, server, auth)

    def create_location_hdfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationHdfApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for a Hadoop Distributed File System (HDFS). DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses HDFS clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_location_hdfs(x_amz_target, request_options=request_options))

    def describe_location_hdfs(
        self, x_amz_target: XAmzTargetDescribeLocationHdfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides details about how an DataSync transfer location for a Hadoop Distributed File System (HDFS) is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_location_hdfs(x_amz_target, request_options=request_options))

    def update_location_hdfs(
        self, x_amz_target: XAmzTargetUpdateLocationHdfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the following configuration parameters of the Hadoop Distributed File System (HDFS) transfer
        location that you're using with DataSync. For more information, see Configuring DataSync transfers with an HDFS
        cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_location_hdfs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LocationHdfWithRawResponse:
        return self._with_raw_response


class AsyncLocationHdf:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocationHdfWithRawResponse(client, server, auth)

    async def create_location_hdfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationHdfApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for a Hadoop Distributed File System (HDFS). DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses HDFS clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_location_hdfs(x_amz_target, request_options=request_options))

    async def describe_location_hdfs(
        self,
        x_amz_target: XAmzTargetDescribeLocationHdfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for a Hadoop Distributed File System (HDFS) is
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
            await self._with_raw_response.describe_location_hdfs(x_amz_target, request_options=request_options)
        )

    async def update_location_hdfs(
        self,
        x_amz_target: XAmzTargetUpdateLocationHdfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the Hadoop Distributed File System (HDFS) transfer
        location that you're using with DataSync. For more information, see Configuring DataSync transfers with an HDFS
        cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_location_hdfs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLocationHdfWithRawResponse:
        return self._with_raw_response


class LocationHdfWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_location_hdfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationHdfApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationHdfsErrorBody]:
        """Creates a transfer location for a Hadoop Distributed File System (HDFS). DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses HDFS clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationHdfs"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationHdfApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_location_hdfs_error_mapper,
            request_options=request_options,
        )

    def describe_location_hdfs(
        self, x_amz_target: XAmzTargetDescribeLocationHdfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLocationHdfsErrorBody]:
        """Provides details about how an DataSync transfer location for a Hadoop Distributed File System (HDFS) is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationHdfs"),
            headers=[
                param[XAmzTargetDescribeLocationHdfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_location_hdfs_error_mapper,
            request_options=request_options,
        )

    def update_location_hdfs(
        self, x_amz_target: XAmzTargetUpdateLocationHdfsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateLocationHdfsErrorBody]:
        """Modifies the following configuration parameters of the Hadoop Distributed File System (HDFS) transfer
        location that you're using with DataSync. For more information, see Configuring DataSync transfers with an HDFS
        cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationHdfs"),
            headers=[
                param[XAmzTargetUpdateLocationHdfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_location_hdfs_error_mapper,
            request_options=request_options,
        )


class AsyncLocationHdfWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_location_hdfs(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationHdfApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationHdfsErrorBody]:
        """Creates a transfer location for a Hadoop Distributed File System (HDFS). DataSync can use this location as a
        source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses HDFS clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationHdfs"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationHdfApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_location_hdfs_error_mapper,
            request_options=request_options,
        )

    async def describe_location_hdfs(
        self,
        x_amz_target: XAmzTargetDescribeLocationHdfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationHdfsErrorBody]:
        """Provides details about how an DataSync transfer location for a Hadoop Distributed File System (HDFS) is
        configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationHdfs"),
            headers=[
                param[XAmzTargetDescribeLocationHdfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_location_hdfs_error_mapper,
            request_options=request_options,
        )

    async def update_location_hdfs(
        self,
        x_amz_target: XAmzTargetUpdateLocationHdfsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationHdfsErrorBody]:
        """Modifies the following configuration parameters of the Hadoop Distributed File System (HDFS) transfer
        location that you're using with DataSync. For more information, see Configuring DataSync transfers with an HDFS
        cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationHdfs"),
            headers=[
                param[XAmzTargetUpdateLocationHdfsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_location_hdfs_error_mapper,
            request_options=request_options,
        )
