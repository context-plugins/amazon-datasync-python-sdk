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
from ..errors.cancel_task_execution_error import CancelTaskExecutionErrorBody, cancel_task_execution_error_mapper
from ..errors.describe_task_execution_error import DescribeTaskExecutionErrorBody, describe_task_execution_error_mapper
from ..errors.list_task_executions_error import ListTaskExecutionsErrorBody, list_task_executions_error_mapper
from ..errors.start_task_execution2_error import StartTaskExecution2ErrorBody, start_task_execution2_error_mapper
from ..errors.update_task_execution_error import UpdateTaskExecutionErrorBody, update_task_execution_error_mapper
from ..models.enums.x_amz_target_aws_data_sync_task_execution_api import XAmzTargetAwsDataSyncTaskExecutionApiOrStr
from ..models.enums.x_amz_target_describe_task_execution import XAmzTargetDescribeTaskExecutionOrStr
from ..models.enums.x_amz_target_list_task_executions import XAmzTargetListTaskExecutionsOrStr
from ..models.enums.x_amz_target_start_task_execution import XAmzTargetStartTaskExecutionOrStr
from ..models.enums.x_amz_target_update_task_execution import XAmzTargetUpdateTaskExecutionOrStr
from ..server.server import Server


class TaskExecution:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TaskExecutionWithRawResponse(client, server, auth)

    def cancel_task_execution(
        self,
        x_amz_target: XAmzTargetAwsDataSyncTaskExecutionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Stops an DataSync task execution that's in progress. The transfer of some files are abruptly interrupted.
        File contents that're transferred to the destination might be incomplete or inconsistent with the source files.
        However, if you start a new task execution using the same task and allow it to finish, file content on the
        destination will be complete and consistent. This applies to other unexpected failures that interrupt a task
        execution. In all of these cases, DataSync successfully completes the transfer when you start the next task
        execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_task_execution(x_amz_target, request_options=request_options))

    def describe_task_execution(
        self, x_amz_target: XAmzTargetDescribeTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides information about an execution of your DataSync task. You can use this operation to help monitor the
        progress of an ongoing data transfer or check the results of the transfer. Some DescribeTaskExecution response
        elements are only relevant to a specific task mode. For information, see Understanding task mode differences and
        Understanding data transfer performance counters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_task_execution(x_amz_target, request_options=request_options))

    def list_task_executions(
        self, x_amz_target: XAmzTargetListTaskExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of executions for an DataSync transfer task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_task_executions(x_amz_target, request_options=request_options))

    def start_task_execution2(
        self, x_amz_target: XAmzTargetStartTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts an DataSync transfer task. For each task, you can only run one task execution at a time. There are
        several steps to a task execution. For more information, see Task execution statuses. If you're planning to
        transfer data to or from an Amazon S3 location, review how DataSync can affect your S3 request charges and the
        DataSync pricing page before you begin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_task_execution2(x_amz_target, request_options=request_options))

    def update_task_execution(
        self, x_amz_target: XAmzTargetUpdateTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the configuration of a running DataSync task execution. Currently, the only Option that you can
        modify with UpdateTaskExecution is BytesPerSecond , which throttles bandwidth for a running or queued task
        execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_task_execution(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TaskExecutionWithRawResponse:
        return self._with_raw_response


class AsyncTaskExecution:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTaskExecutionWithRawResponse(client, server, auth)

    async def cancel_task_execution(
        self,
        x_amz_target: XAmzTargetAwsDataSyncTaskExecutionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops an DataSync task execution that's in progress. The transfer of some files are abruptly interrupted.
        File contents that're transferred to the destination might be incomplete or inconsistent with the source files.
        However, if you start a new task execution using the same task and allow it to finish, file content on the
        destination will be complete and consistent. This applies to other unexpected failures that interrupt a task
        execution. In all of these cases, DataSync successfully completes the transfer when you start the next task
        execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_task_execution(x_amz_target, request_options=request_options)
        )

    async def describe_task_execution(
        self,
        x_amz_target: XAmzTargetDescribeTaskExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides information about an execution of your DataSync task. You can use this operation to help monitor the
        progress of an ongoing data transfer or check the results of the transfer. Some DescribeTaskExecution response
        elements are only relevant to a specific task mode. For information, see Understanding task mode differences and
        Understanding data transfer performance counters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_task_execution(x_amz_target, request_options=request_options)
        )

    async def list_task_executions(
        self,
        x_amz_target: XAmzTargetListTaskExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of executions for an DataSync transfer task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_task_executions(x_amz_target, request_options=request_options))

    async def start_task_execution2(
        self,
        x_amz_target: XAmzTargetStartTaskExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts an DataSync transfer task. For each task, you can only run one task execution at a time. There are
        several steps to a task execution. For more information, see Task execution statuses. If you're planning to
        transfer data to or from an Amazon S3 location, review how DataSync can affect your S3 request charges and the
        DataSync pricing page before you begin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_task_execution2(x_amz_target, request_options=request_options)
        )

    async def update_task_execution(
        self,
        x_amz_target: XAmzTargetUpdateTaskExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the configuration of a running DataSync task execution. Currently, the only Option that you can
        modify with UpdateTaskExecution is BytesPerSecond , which throttles bandwidth for a running or queued task
        execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_task_execution(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTaskExecutionWithRawResponse:
        return self._with_raw_response


class TaskExecutionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_task_execution(
        self,
        x_amz_target: XAmzTargetAwsDataSyncTaskExecutionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelTaskExecutionErrorBody]:
        """Stops an DataSync task execution that's in progress. The transfer of some files are abruptly interrupted.
        File contents that're transferred to the destination might be incomplete or inconsistent with the source files.
        However, if you start a new task execution using the same task and allow it to finish, file content on the
        destination will be complete and consistent. This applies to other unexpected failures that interrupt a task
        execution. In all of these cases, DataSync successfully completes the transfer when you start the next task
        execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelTaskExecution"),
            headers=[
                param[XAmzTargetAwsDataSyncTaskExecutionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_task_execution_error_mapper,
            request_options=request_options,
        )

    def describe_task_execution(
        self, x_amz_target: XAmzTargetDescribeTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTaskExecutionErrorBody]:
        """Provides information about an execution of your DataSync task. You can use this operation to help monitor the
        progress of an ongoing data transfer or check the results of the transfer. Some DescribeTaskExecution response
        elements are only relevant to a specific task mode. For information, see Understanding task mode differences and
        Understanding data transfer performance counters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTaskExecution"),
            headers=[
                param[XAmzTargetDescribeTaskExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_task_execution_error_mapper,
            request_options=request_options,
        )

    def list_task_executions(
        self, x_amz_target: XAmzTargetListTaskExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTaskExecutionsErrorBody]:
        """Returns a list of executions for an DataSync transfer task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTaskExecutions"),
            headers=[
                param[XAmzTargetListTaskExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_task_executions_error_mapper,
            request_options=request_options,
        )

    def start_task_execution2(
        self, x_amz_target: XAmzTargetStartTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartTaskExecution2ErrorBody]:
        """Starts an DataSync transfer task. For each task, you can only run one task execution at a time. There are
        several steps to a task execution. For more information, see Task execution statuses. If you're planning to
        transfer data to or from an Amazon S3 location, review how DataSync can affect your S3 request charges and the
        DataSync pricing page before you begin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartTaskExecution"),
            headers=[
                param[XAmzTargetStartTaskExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_task_execution2_error_mapper,
            request_options=request_options,
        )

    def update_task_execution(
        self, x_amz_target: XAmzTargetUpdateTaskExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTaskExecutionErrorBody]:
        """Updates the configuration of a running DataSync task execution. Currently, the only Option that you can
        modify with UpdateTaskExecution is BytesPerSecond , which throttles bandwidth for a running or queued task
        execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTaskExecution"),
            headers=[
                param[XAmzTargetUpdateTaskExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_task_execution_error_mapper,
            request_options=request_options,
        )


class AsyncTaskExecutionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_task_execution(
        self,
        x_amz_target: XAmzTargetAwsDataSyncTaskExecutionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelTaskExecutionErrorBody]:
        """Stops an DataSync task execution that's in progress. The transfer of some files are abruptly interrupted.
        File contents that're transferred to the destination might be incomplete or inconsistent with the source files.
        However, if you start a new task execution using the same task and allow it to finish, file content on the
        destination will be complete and consistent. This applies to other unexpected failures that interrupt a task
        execution. In all of these cases, DataSync successfully completes the transfer when you start the next task
        execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelTaskExecution"),
            headers=[
                param[XAmzTargetAwsDataSyncTaskExecutionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_task_execution_error_mapper,
            request_options=request_options,
        )

    async def describe_task_execution(
        self,
        x_amz_target: XAmzTargetDescribeTaskExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTaskExecutionErrorBody]:
        """Provides information about an execution of your DataSync task. You can use this operation to help monitor the
        progress of an ongoing data transfer or check the results of the transfer. Some DescribeTaskExecution response
        elements are only relevant to a specific task mode. For information, see Understanding task mode differences and
        Understanding data transfer performance counters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTaskExecution"),
            headers=[
                param[XAmzTargetDescribeTaskExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_task_execution_error_mapper,
            request_options=request_options,
        )

    async def list_task_executions(
        self,
        x_amz_target: XAmzTargetListTaskExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTaskExecutionsErrorBody]:
        """Returns a list of executions for an DataSync transfer task.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTaskExecutions"),
            headers=[
                param[XAmzTargetListTaskExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_task_executions_error_mapper,
            request_options=request_options,
        )

    async def start_task_execution2(
        self,
        x_amz_target: XAmzTargetStartTaskExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartTaskExecution2ErrorBody]:
        """Starts an DataSync transfer task. For each task, you can only run one task execution at a time. There are
        several steps to a task execution. For more information, see Task execution statuses. If you're planning to
        transfer data to or from an Amazon S3 location, review how DataSync can affect your S3 request charges and the
        DataSync pricing page before you begin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartTaskExecution"),
            headers=[
                param[XAmzTargetStartTaskExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_task_execution2_error_mapper,
            request_options=request_options,
        )

    async def update_task_execution(
        self,
        x_amz_target: XAmzTargetUpdateTaskExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateTaskExecutionErrorBody]:
        """Updates the configuration of a running DataSync task execution. Currently, the only Option that you can
        modify with UpdateTaskExecution is BytesPerSecond , which throttles bandwidth for a running or queued task
        execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTaskExecution"),
            headers=[
                param[XAmzTargetUpdateTaskExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_task_execution_error_mapper,
            request_options=request_options,
        )
