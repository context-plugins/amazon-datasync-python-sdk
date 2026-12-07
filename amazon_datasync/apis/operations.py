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
from ..errors.delete_location_error import DeleteLocationErrorBody, delete_location_error_mapper
from ..errors.delete_task_error import DeleteTaskErrorBody, delete_task_error_mapper
from ..errors.describe_location_s3_error import DescribeLocationS3ErrorBody, describe_location_s3_error_mapper
from ..errors.list_locations_error import ListLocationsErrorBody, list_locations_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_location_s3_error import UpdateLocationS3ErrorBody, update_location_s3_error_mapper
from ..errors.update_task_error import UpdateTaskErrorBody, update_task_error_mapper
from ..models.enums.x_amz_target_aws_data_sync_operations_api import XAmzTargetAwsDataSyncOperationsApiOrStr
from ..models.enums.x_amz_target_delete_location import XAmzTargetDeleteLocationOrStr
from ..models.enums.x_amz_target_delete_task import XAmzTargetDeleteTaskOrStr
from ..models.enums.x_amz_target_list_locations import XAmzTargetListLocationsOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_location_s3 import XAmzTargetUpdateLocationS3OrStr
from ..models.enums.x_amz_target_update_task import XAmzTargetUpdateTaskOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def delete_location(
        self, x_amz_target: XAmzTargetDeleteLocationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a transfer location resource from DataSync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_location(x_amz_target, request_options=request_options))

    def delete_task(
        self, x_amz_target: XAmzTargetDeleteTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a transfer task resource from DataSync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_task(x_amz_target, request_options=request_options))

    def describe_location_s3(
        self,
        x_amz_target: XAmzTargetAwsDataSyncOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for an S3 bucket is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_location_s3(x_amz_target, request_options=request_options))

    def list_locations(
        self, x_amz_target: XAmzTargetListLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of source and destination locations. If you have more locations than are returned in a
        response (that is, the response returns only a truncated list of your agents), the response contains a token
        that you can specify in your next request to fetch the next page of locations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_locations(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns all the tags associated with an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Applies a tag to an Amazon Web Services resource. Tags are key-value pairs that can help you manage, filter,
        and search for your resources. These include DataSync resources, such as locations, tasks, and task executions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_location_s3(
        self, x_amz_target: XAmzTargetUpdateLocationS3OrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the following configuration parameters of the Amazon S3 transfer location that you're using with
        DataSync. Before you begin, make sure that you read the following topics: Storage class considerations with
        Amazon S3 locations Evaluating S3 request costs when using DataSync

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_location_s3(x_amz_target, request_options=request_options))

    def update_task(
        self, x_amz_target: XAmzTargetUpdateTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the configuration of a task, which defines where and how DataSync transfers your data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_task(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def delete_location(
        self, x_amz_target: XAmzTargetDeleteLocationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a transfer location resource from DataSync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_location(x_amz_target, request_options=request_options))

    async def delete_task(
        self, x_amz_target: XAmzTargetDeleteTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a transfer task resource from DataSync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_task(x_amz_target, request_options=request_options))

    async def describe_location_s3(
        self,
        x_amz_target: XAmzTargetAwsDataSyncOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details about how an DataSync transfer location for an S3 bucket is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_location_s3(x_amz_target, request_options=request_options))

    async def list_locations(
        self, x_amz_target: XAmzTargetListLocationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of source and destination locations. If you have more locations than are returned in a
        response (that is, the response returns only a truncated list of your agents), the response contains a token
        that you can specify in your next request to fetch the next page of locations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_locations(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns all the tags associated with an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Applies a tag to an Amazon Web Services resource. Tags are key-value pairs that can help you manage, filter,
        and search for your resources. These include DataSync resources, such as locations, tasks, and task executions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_location_s3(
        self, x_amz_target: XAmzTargetUpdateLocationS3OrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the following configuration parameters of the Amazon S3 transfer location that you're using with
        DataSync. Before you begin, make sure that you read the following topics: Storage class considerations with
        Amazon S3 locations Evaluating S3 request costs when using DataSync

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_location_s3(x_amz_target, request_options=request_options))

    async def update_task(
        self, x_amz_target: XAmzTargetUpdateTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the configuration of a task, which defines where and how DataSync transfers your data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_task(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_location(
        self, x_amz_target: XAmzTargetDeleteLocationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLocationErrorBody]:
        """Deletes a transfer location resource from DataSync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLocation"),
            headers=[
                param[XAmzTargetDeleteLocationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_location_error_mapper,
            request_options=request_options,
        )

    def delete_task(
        self, x_amz_target: XAmzTargetDeleteTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTaskErrorBody]:
        """Deletes a transfer task resource from DataSync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTask"),
            headers=[
                param[XAmzTargetDeleteTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_task_error_mapper,
            request_options=request_options,
        )

    def describe_location_s3(
        self,
        x_amz_target: XAmzTargetAwsDataSyncOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationS3ErrorBody]:
        """Provides details about how an DataSync transfer location for an S3 bucket is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationS3"),
            headers=[
                param[XAmzTargetAwsDataSyncOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_location_s3_error_mapper,
            request_options=request_options,
        )

    def list_locations(
        self, x_amz_target: XAmzTargetListLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLocationsErrorBody]:
        """Returns a list of source and destination locations. If you have more locations than are returned in a
        response (that is, the response returns only a truncated list of your agents), the response contains a token
        that you can specify in your next request to fetch the next page of locations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLocations"),
            headers=[
                param[XAmzTargetListLocationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_locations_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Returns all the tags associated with an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Applies a tag to an Amazon Web Services resource. Tags are key-value pairs that can help you manage, filter,
        and search for your resources. These include DataSync resources, such as locations, tasks, and task executions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags from an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_location_s3(
        self, x_amz_target: XAmzTargetUpdateLocationS3OrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateLocationS3ErrorBody]:
        """Modifies the following configuration parameters of the Amazon S3 transfer location that you're using with
        DataSync. Before you begin, make sure that you read the following topics: Storage class considerations with
        Amazon S3 locations Evaluating S3 request costs when using DataSync

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationS3"),
            headers=[
                param[XAmzTargetUpdateLocationS3OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_location_s3_error_mapper,
            request_options=request_options,
        )

    def update_task(
        self, x_amz_target: XAmzTargetUpdateTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTaskErrorBody]:
        """Updates the configuration of a task, which defines where and how DataSync transfers your data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTask"),
            headers=[
                param[XAmzTargetUpdateTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_task_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_location(
        self, x_amz_target: XAmzTargetDeleteLocationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLocationErrorBody]:
        """Deletes a transfer location resource from DataSync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLocation"),
            headers=[
                param[XAmzTargetDeleteLocationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_location_error_mapper,
            request_options=request_options,
        )

    async def delete_task(
        self, x_amz_target: XAmzTargetDeleteTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTaskErrorBody]:
        """Deletes a transfer task resource from DataSync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTask"),
            headers=[
                param[XAmzTargetDeleteTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_task_error_mapper,
            request_options=request_options,
        )

    async def describe_location_s3(
        self,
        x_amz_target: XAmzTargetAwsDataSyncOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLocationS3ErrorBody]:
        """Provides details about how an DataSync transfer location for an S3 bucket is configured.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeLocationS3"),
            headers=[
                param[XAmzTargetAwsDataSyncOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_location_s3_error_mapper,
            request_options=request_options,
        )

    async def list_locations(
        self, x_amz_target: XAmzTargetListLocationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLocationsErrorBody]:
        """Returns a list of source and destination locations. If you have more locations than are returned in a
        response (that is, the response returns only a truncated list of your agents), the response contains a token
        that you can specify in your next request to fetch the next page of locations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListLocations"),
            headers=[
                param[XAmzTargetListLocationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_locations_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Returns all the tags associated with an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Applies a tag to an Amazon Web Services resource. Tags are key-value pairs that can help you manage, filter,
        and search for your resources. These include DataSync resources, such as locations, tasks, and task executions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags from an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_location_s3(
        self, x_amz_target: XAmzTargetUpdateLocationS3OrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateLocationS3ErrorBody]:
        """Modifies the following configuration parameters of the Amazon S3 transfer location that you're using with
        DataSync. Before you begin, make sure that you read the following topics: Storage class considerations with
        Amazon S3 locations Evaluating S3 request costs when using DataSync

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateLocationS3"),
            headers=[
                param[XAmzTargetUpdateLocationS3OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_location_s3_error_mapper,
            request_options=request_options,
        )

    async def update_task(
        self, x_amz_target: XAmzTargetUpdateTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTaskErrorBody]:
        """Updates the configuration of a task, which defines where and how DataSync transfers your data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTask"),
            headers=[
                param[XAmzTargetUpdateTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_task_error_mapper,
            request_options=request_options,
        )
