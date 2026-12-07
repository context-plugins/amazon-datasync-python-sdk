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
from ..errors.create_agent2_error import CreateAgent2ErrorBody, create_agent2_error_mapper
from ..errors.create_location_s3_error import CreateLocationS3ErrorBody, create_location_s3_error_mapper
from ..errors.create_task_error import CreateTaskErrorBody, create_task_error_mapper
from ..errors.describe_task_error import DescribeTaskErrorBody, describe_task_error_mapper
from ..errors.list_tasks_error import ListTasksErrorBody, list_tasks_error_mapper
from ..errors.start_task_execution_error import StartTaskExecutionErrorBody, start_task_execution_error_mapper
from ..models.enums.x_amz_target_aws_data_sync_amazon_datasync_rest_api_api import (
    XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr,
)
from ..models.enums.x_amz_target_create_agent import XAmzTargetCreateAgentOrStr
from ..models.enums.x_amz_target_create_location_s3 import XAmzTargetCreateLocationS3OrStr
from ..models.enums.x_amz_target_create_task import XAmzTargetCreateTaskOrStr
from ..models.enums.x_amz_target_describe_task import XAmzTargetDescribeTaskOrStr
from ..models.enums.x_amz_target_list_tasks import XAmzTargetListTasksOrStr
from ..server.server import Server


class AmazonDatasyncRestApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AmazonDatasyncRestApiWithRawResponse(client, server, auth)

    def create_agent2(
        self, x_amz_target: XAmzTargetCreateAgentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Activates an DataSync agent that you deploy in your storage environment. The activation process associates
        the agent with your Amazon Web Services account. If you haven't deployed an agent yet, see Do I need a DataSync
        agent?

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_agent2(x_amz_target, request_options=request_options))

    def create_location_s3(
        self, x_amz_target: XAmzTargetCreateLocationS3OrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a transfer location for an Amazon S3 bucket. DataSync can use this location as a source or
        destination for transferring data. Before you begin, make sure that you read the following topics: Storage class
        considerations with Amazon S3 locations Evaluating S3 request costs when using DataSync For more information,
        see Configuring transfers with Amazon S3.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_location_s3(x_amz_target, request_options=request_options))

    def create_task(
        self, x_amz_target: XAmzTargetCreateTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Configures a task, which defines where and how DataSync transfers your data. A task includes a source
        location, destination location, and transfer options (such as bandwidth limits, scheduling, and more). If you're
        planning to transfer data to or from an Amazon S3 location, review how DataSync can affect your S3 request
        charges and the DataSync pricing page before you begin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_task(x_amz_target, request_options=request_options))

    def describe_task(
        self, x_amz_target: XAmzTargetDescribeTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides information about a task, which defines where and how DataSync transfers your data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_task(x_amz_target, request_options=request_options))

    def list_tasks(
        self, x_amz_target: XAmzTargetListTasksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of the DataSync tasks you created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tasks(x_amz_target, request_options=request_options))

    def start_task_execution(
        self,
        x_amz_target: XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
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
        return unwrap(self._with_raw_response.start_task_execution(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AmazonDatasyncRestApiWithRawResponse:
        return self._with_raw_response


class AsyncAmazonDatasyncRestApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAmazonDatasyncRestApiWithRawResponse(client, server, auth)

    async def create_agent2(
        self, x_amz_target: XAmzTargetCreateAgentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Activates an DataSync agent that you deploy in your storage environment. The activation process associates
        the agent with your Amazon Web Services account. If you haven't deployed an agent yet, see Do I need a DataSync
        agent?

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_agent2(x_amz_target, request_options=request_options))

    async def create_location_s3(
        self, x_amz_target: XAmzTargetCreateLocationS3OrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a transfer location for an Amazon S3 bucket. DataSync can use this location as a source or
        destination for transferring data. Before you begin, make sure that you read the following topics: Storage class
        considerations with Amazon S3 locations Evaluating S3 request costs when using DataSync For more information,
        see Configuring transfers with Amazon S3.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_location_s3(x_amz_target, request_options=request_options))

    async def create_task(
        self, x_amz_target: XAmzTargetCreateTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Configures a task, which defines where and how DataSync transfers your data. A task includes a source
        location, destination location, and transfer options (such as bandwidth limits, scheduling, and more). If you're
        planning to transfer data to or from an Amazon S3 location, review how DataSync can affect your S3 request
        charges and the DataSync pricing page before you begin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_task(x_amz_target, request_options=request_options))

    async def describe_task(
        self, x_amz_target: XAmzTargetDescribeTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Provides information about a task, which defines where and how DataSync transfers your data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_task(x_amz_target, request_options=request_options))

    async def list_tasks(
        self, x_amz_target: XAmzTargetListTasksOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of the DataSync tasks you created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_tasks(x_amz_target, request_options=request_options))

    async def start_task_execution(
        self,
        x_amz_target: XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr,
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
        return unwrap(await self._with_raw_response.start_task_execution(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAmazonDatasyncRestApiWithRawResponse:
        return self._with_raw_response


class AmazonDatasyncRestApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_agent2(
        self, x_amz_target: XAmzTargetCreateAgentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAgent2ErrorBody]:
        """Activates an DataSync agent that you deploy in your storage environment. The activation process associates
        the agent with your Amazon Web Services account. If you haven't deployed an agent yet, see Do I need a DataSync
        agent?

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAgent"),
            headers=[
                param[XAmzTargetCreateAgentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_agent2_error_mapper,
            request_options=request_options,
        )

    def create_location_s3(
        self, x_amz_target: XAmzTargetCreateLocationS3OrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateLocationS3ErrorBody]:
        """Creates a transfer location for an Amazon S3 bucket. DataSync can use this location as a source or
        destination for transferring data. Before you begin, make sure that you read the following topics: Storage class
        considerations with Amazon S3 locations Evaluating S3 request costs when using DataSync For more information,
        see Configuring transfers with Amazon S3.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationS3"),
            headers=[
                param[XAmzTargetCreateLocationS3OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_location_s3_error_mapper,
            request_options=request_options,
        )

    def create_task(
        self, x_amz_target: XAmzTargetCreateTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateTaskErrorBody]:
        """Configures a task, which defines where and how DataSync transfers your data. A task includes a source
        location, destination location, and transfer options (such as bandwidth limits, scheduling, and more). If you're
        planning to transfer data to or from an Amazon S3 location, review how DataSync can affect your S3 request
        charges and the DataSync pricing page before you begin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTask"),
            headers=[
                param[XAmzTargetCreateTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_task_error_mapper,
            request_options=request_options,
        )

    def describe_task(
        self, x_amz_target: XAmzTargetDescribeTaskOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTaskErrorBody]:
        """Provides information about a task, which defines where and how DataSync transfers your data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTask"),
            headers=[
                param[XAmzTargetDescribeTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_task_error_mapper,
            request_options=request_options,
        )

    def list_tasks(
        self, x_amz_target: XAmzTargetListTasksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTasksErrorBody]:
        """Returns a list of the DataSync tasks you created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTasks"),
            headers=[
                param[XAmzTargetListTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tasks_error_mapper,
            request_options=request_options,
        )

    def start_task_execution(
        self,
        x_amz_target: XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartTaskExecutionErrorBody]:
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
                param[XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_task_execution_error_mapper,
            request_options=request_options,
        )


class AsyncAmazonDatasyncRestApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_agent2(
        self, x_amz_target: XAmzTargetCreateAgentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAgent2ErrorBody]:
        """Activates an DataSync agent that you deploy in your storage environment. The activation process associates
        the agent with your Amazon Web Services account. If you haven't deployed an agent yet, see Do I need a DataSync
        agent?

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAgent"),
            headers=[
                param[XAmzTargetCreateAgentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_agent2_error_mapper,
            request_options=request_options,
        )

    async def create_location_s3(
        self, x_amz_target: XAmzTargetCreateLocationS3OrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateLocationS3ErrorBody]:
        """Creates a transfer location for an Amazon S3 bucket. DataSync can use this location as a source or
        destination for transferring data. Before you begin, make sure that you read the following topics: Storage class
        considerations with Amazon S3 locations Evaluating S3 request costs when using DataSync For more information,
        see Configuring transfers with Amazon S3.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateLocationS3"),
            headers=[
                param[XAmzTargetCreateLocationS3OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_location_s3_error_mapper,
            request_options=request_options,
        )

    async def create_task(
        self, x_amz_target: XAmzTargetCreateTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateTaskErrorBody]:
        """Configures a task, which defines where and how DataSync transfers your data. A task includes a source
        location, destination location, and transfer options (such as bandwidth limits, scheduling, and more). If you're
        planning to transfer data to or from an Amazon S3 location, review how DataSync can affect your S3 request
        charges and the DataSync pricing page before you begin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTask"),
            headers=[
                param[XAmzTargetCreateTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_task_error_mapper,
            request_options=request_options,
        )

    async def describe_task(
        self, x_amz_target: XAmzTargetDescribeTaskOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTaskErrorBody]:
        """Provides information about a task, which defines where and how DataSync transfers your data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTask"),
            headers=[
                param[XAmzTargetDescribeTaskOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_task_error_mapper,
            request_options=request_options,
        )

    async def list_tasks(
        self, x_amz_target: XAmzTargetListTasksOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTasksErrorBody]:
        """Returns a list of the DataSync tasks you created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTasks"),
            headers=[
                param[XAmzTargetListTasksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tasks_error_mapper,
            request_options=request_options,
        )

    async def start_task_execution(
        self,
        x_amz_target: XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartTaskExecutionErrorBody]:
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
                param[XAmzTargetAwsDataSyncAmazonDatasyncRestApiApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_task_execution_error_mapper,
            request_options=request_options,
        )
