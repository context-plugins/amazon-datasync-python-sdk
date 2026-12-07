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
from ..errors.create_location_azure_blob_error import (
    CreateLocationAzureBlobErrorBody,
    create_location_azure_blob_error_mapper,
)
from ..errors.describe_location_azure_blob_error import (
    DescribeLocationAzureBlobErrorBody,
    describe_location_azure_blob_error_mapper,
)
from ..errors.update_location_azure_blob_error import (
    UpdateLocationAzureBlobErrorBody,
    update_location_azure_blob_error_mapper,
)
from ..models.enums.x_amz_target_aws_data_sync_location_azure_blob_api import (
    XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr,
)
from ..models.enums.x_amz_target_describe_location_azure_blob import XAmzTargetDescribeLocationAzureBlobOrStr
from ..models.enums.x_amz_target_update_location_azure_blob import XAmzTargetUpdateLocationAzureBlobOrStr
from ..server.server import Server


class LocationAzureBlob:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocationAzureBlobWithRawResponse(client, server, auth)

    def create_location_azure_blob(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for a Microsoft Azure Blob Storage container. DataSync can use this location as a
        transfer source or destination. You can make transfers with or without a DataSync agent that connects to your
        container. Before you begin, make sure you know how DataSync accesses Azure Blob Storage and works with access
        tiers and blob types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_location_azure_blob(x_amz_target, request_options=request_options))

    def describe_location_azure_blob(
        self,
        x_amz_target: XAmzTargetDescribeLocationAzureBlobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for Microsoft Azure Blob Storage is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_location_azure_blob(x_amz_target, request_options=request_options)
        )

    def update_location_azure_blob(
        self,
        x_amz_target: XAmzTargetUpdateLocationAzureBlobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configurations of the Microsoft Azure Blob Storage transfer location that you're using
        with DataSync. For more information, see Configuring DataSync transfers with Azure Blob Storage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_location_azure_blob(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LocationAzureBlobWithRawResponse:
        return self._with_raw_response


class AsyncLocationAzureBlob:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocationAzureBlobWithRawResponse(client, server, auth)

    async def create_location_azure_blob(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transfer location for a Microsoft Azure Blob Storage container. DataSync can use this location as a
        transfer source or destination. You can make transfers with or without a DataSync agent that connects to your
        container. Before you begin, make sure you know how DataSync accesses Azure Blob Storage and works with access
        tiers and blob types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_location_azure_blob(x_amz_target, request_options=request_options)
        )

    async def describe_location_azure_blob(
        self,
        x_amz_target: XAmzTargetDescribeLocationAzureBlobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for Microsoft Azure Blob Storage is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_location_azure_blob(x_amz_target, request_options=request_options)
        )

    async def update_location_azure_blob(
        self,
        x_amz_target: XAmzTargetUpdateLocationAzureBlobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the following configurations of the Microsoft Azure Blob Storage transfer location that you're using
        with DataSync. For more information, see Configuring DataSync transfers with Azure Blob Storage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_location_azure_blob(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLocationAzureBlobWithRawResponse:
        return self._with_raw_response


class LocationAzureBlobWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_location_azure_blob(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationAzureBlobErrorBody]:
        """Creates a transfer location for a Microsoft Azure Blob Storage container. DataSync can use this location as a
        transfer source or destination. You can make transfers with or without a DataSync agent that connects to your
        container. Before you begin, make sure you know how DataSync accesses Azure Blob Storage and works with access
        tiers and blob types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationAzureBlob"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_location_azure_blob_error_mapper,
            request_options=request_options,
        )

    def describe_location_azure_blob(
        self,
        x_amz_target: XAmzTargetDescribeLocationAzureBlobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationAzureBlobErrorBody]:
        """Provides details about how an DataSync transfer location for Microsoft Azure Blob Storage is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationAzureBlob"),
            headers=[
                param[XAmzTargetDescribeLocationAzureBlobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_location_azure_blob_error_mapper,
            request_options=request_options,
        )

    def update_location_azure_blob(
        self,
        x_amz_target: XAmzTargetUpdateLocationAzureBlobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationAzureBlobErrorBody]:
        """Modifies the following configurations of the Microsoft Azure Blob Storage transfer location that you're using
        with DataSync. For more information, see Configuring DataSync transfers with Azure Blob Storage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationAzureBlob"),
            headers=[
                param[XAmzTargetUpdateLocationAzureBlobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_location_azure_blob_error_mapper,
            request_options=request_options,
        )


class AsyncLocationAzureBlobWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_location_azure_blob(
        self,
        x_amz_target: XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLocationAzureBlobErrorBody]:
        """Creates a transfer location for a Microsoft Azure Blob Storage container. DataSync can use this location as a
        transfer source or destination. You can make transfers with or without a DataSync agent that connects to your
        container. Before you begin, make sure you know how DataSync accesses Azure Blob Storage and works with access
        tiers and blob types.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationAzureBlob"),
            headers=[
                param[XAmzTargetAwsDataSyncLocationAzureBlobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_location_azure_blob_error_mapper,
            request_options=request_options,
        )

    async def describe_location_azure_blob(
        self,
        x_amz_target: XAmzTargetDescribeLocationAzureBlobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationAzureBlobErrorBody]:
        """Provides details about how an DataSync transfer location for Microsoft Azure Blob Storage is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationAzureBlob"),
            headers=[
                param[XAmzTargetDescribeLocationAzureBlobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_location_azure_blob_error_mapper,
            request_options=request_options,
        )

    async def update_location_azure_blob(
        self,
        x_amz_target: XAmzTargetUpdateLocationAzureBlobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateLocationAzureBlobErrorBody]:
        """Modifies the following configurations of the Microsoft Azure Blob Storage transfer location that you're using
        with DataSync. For more information, see Configuring DataSync transfers with Azure Blob Storage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationAzureBlob"),
            headers=[
                param[XAmzTargetUpdateLocationAzureBlobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_location_azure_blob_error_mapper,
            request_options=request_options,
        )
