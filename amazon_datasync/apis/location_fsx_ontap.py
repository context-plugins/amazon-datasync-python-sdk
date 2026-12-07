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
from ..errors.create_location_fsx_ontap_error import (
    CreateLocationFsxOntapErrorBody,
    create_location_fsx_ontap_error_mapper,
)
from ..errors.describe_location_fsx_ontap_error import (
    DescribeLocationFsxOntapErrorBody,
    describe_location_fsx_ontap_error_mapper,
)
from ..errors.update_location_fsx_ontap_error import (
    UpdateLocationFsxOntapErrorBody,
    update_location_fsx_ontap_error_mapper,
)
from ..models.enums.x_amz_target_aws_data_sync_location_fsx_ontap_api import (
    XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr,
)
from ..models.enums.x_amz_target_describe_location_fsx_ontap import XAmzTargetDescribeLocationFsxOntapOrStr
from ..models.enums.x_amz_target_update_location_fsx_ontap import XAmzTargetUpdateLocationFsxOntapOrStr
from ..server.server import Server


class LocationFsxOntap:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocationFsxOntapWithRawResponse(client, server, auth)

    def create_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for an Amazon FSx for NetApp ONTAP file system. DataSync can use this location as
        a source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for ONTAP file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_location_fsx_ontap(x_amz_target, request_options=request_options))

    def describe_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxOntapOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for an Amazon FSx for NetApp ONTAP file system is
        configured. If your location uses SMB, the DescribeLocationFsxOntap operation doesn't actually return a
        Password.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_location_fsx_ontap(x_amz_target, request_options=request_options)
        )

    def update_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxOntapOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the Amazon FSx for NetApp ONTAP transfer location that
        you're using with DataSync. For more information, see Configuring DataSync transfers with FSx for ONTAP.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_location_fsx_ontap(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LocationFsxOntapWithRawResponse:
        return self._with_raw_response


class AsyncLocationFsxOntap:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocationFsxOntapWithRawResponse(client, server, auth)

    async def create_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for an Amazon FSx for NetApp ONTAP file system. DataSync can use this location as
        a source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for ONTAP file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_location_fsx_ontap(x_amz_target, request_options=request_options)
        )

    async def describe_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxOntapOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for an Amazon FSx for NetApp ONTAP file system is
        configured. If your location uses SMB, the DescribeLocationFsxOntap operation doesn't actually return a
        Password.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_location_fsx_ontap(x_amz_target, request_options=request_options)
        )

    async def update_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxOntapOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configuration parameters of the Amazon FSx for NetApp ONTAP transfer location that
        you're using with DataSync. For more information, see Configuring DataSync transfers with FSx for ONTAP.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_location_fsx_ontap(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLocationFsxOntapWithRawResponse:
        return self._with_raw_response


class LocationFsxOntapWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationFsxOntapErrorBody]:
        """Creates a transfer location for an Amazon FSx for NetApp ONTAP file system. DataSync can use this location as
        a source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for ONTAP file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationFsxOntap"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_location_fsx_ontap_error_mapper,
            request_options=request_options,
        )

    def describe_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxOntapOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationFsxOntapErrorBody]:
        """Provides details about how an DataSync transfer location for an Amazon FSx for NetApp ONTAP file system is
        configured. If your location uses SMB, the DescribeLocationFsxOntap operation doesn't actually return a
        Password.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationFsxOntap"),
            headers=[
                param[XAmzTargetDescribeLocationFsxOntapOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_location_fsx_ontap_error_mapper,
            request_options=request_options,
        )

    def update_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxOntapOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationFsxOntapErrorBody]:
        """Modifies the following configuration parameters of the Amazon FSx for NetApp ONTAP transfer location that
        you're using with DataSync. For more information, see Configuring DataSync transfers with FSx for ONTAP.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationFsxOntap"),
            headers=[
                param[XAmzTargetUpdateLocationFsxOntapOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_location_fsx_ontap_error_mapper,
            request_options=request_options,
        )


class AsyncLocationFsxOntapWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationFsxOntapErrorBody]:
        """Creates a transfer location for an Amazon FSx for NetApp ONTAP file system. DataSync can use this location as
        a source or destination for transferring data. Before you begin, make sure that you understand how DataSync
        accesses FSx for ONTAP file systems.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationFsxOntap"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationFsxOntapApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_location_fsx_ontap_error_mapper,
            request_options=request_options,
        )

    async def describe_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetDescribeLocationFsxOntapOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationFsxOntapErrorBody]:
        """Provides details about how an DataSync transfer location for an Amazon FSx for NetApp ONTAP file system is
        configured. If your location uses SMB, the DescribeLocationFsxOntap operation doesn't actually return a
        Password.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationFsxOntap"),
            headers=[
                param[XAmzTargetDescribeLocationFsxOntapOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_location_fsx_ontap_error_mapper,
            request_options=request_options,
        )

    async def update_location_fsx_ontap(
        self,
        x_amz_target: XAmzTargetUpdateLocationFsxOntapOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationFsxOntapErrorBody]:
        """Modifies the following configuration parameters of the Amazon FSx for NetApp ONTAP transfer location that
        you're using with DataSync. For more information, see Configuring DataSync transfers with FSx for ONTAP.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationFsxOntap"),
            headers=[
                param[XAmzTargetUpdateLocationFsxOntapOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_location_fsx_ontap_error_mapper,
            request_options=request_options,
        )
