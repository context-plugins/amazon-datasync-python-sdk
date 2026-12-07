from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.agent import AsyncAgent
from .apis.amazon_datasync_rest_api import AsyncAmazonDatasyncRestApi
from .apis.location_azure_blob import AsyncLocationAzureBlob
from .apis.location_ef import AsyncLocationEf
from .apis.location_fsx_lustre import AsyncLocationFsxLustre
from .apis.location_fsx_ontap import AsyncLocationFsxOntap
from .apis.location_fsx_open_zf import AsyncLocationFsxOpenZf
from .apis.location_fsx_window import AsyncLocationFsxWindow
from .apis.location_hdf import AsyncLocationHdf
from .apis.location_nf import AsyncLocationNf
from .apis.location_object_storage import AsyncLocationObjectStorage
from .apis.location_smb import AsyncLocationSmb
from .apis.operations import AsyncOperations
from .apis.task_execution import AsyncTaskExecution
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonDatasyncClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonDatasyncClient(BaseAmazonDatasyncClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonDatasyncClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_DATASYNC_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def agent(self) -> AsyncAgent:
        return AsyncAgent(self._raw_client, self._server, self._auth)

    @cached_property
    def amazon_datasync_rest_api(self) -> AsyncAmazonDatasyncRestApi:
        return AsyncAmazonDatasyncRestApi(self._raw_client, self._server, self._auth)

    @cached_property
    def location_azure_blob(self) -> AsyncLocationAzureBlob:
        return AsyncLocationAzureBlob(self._raw_client, self._server, self._auth)

    @cached_property
    def location_ef(self) -> AsyncLocationEf:
        return AsyncLocationEf(self._raw_client, self._server, self._auth)

    @cached_property
    def location_fsx_lustre(self) -> AsyncLocationFsxLustre:
        return AsyncLocationFsxLustre(self._raw_client, self._server, self._auth)

    @cached_property
    def location_fsx_ontap(self) -> AsyncLocationFsxOntap:
        return AsyncLocationFsxOntap(self._raw_client, self._server, self._auth)

    @cached_property
    def location_fsx_open_zf(self) -> AsyncLocationFsxOpenZf:
        return AsyncLocationFsxOpenZf(self._raw_client, self._server, self._auth)

    @cached_property
    def location_fsx_window(self) -> AsyncLocationFsxWindow:
        return AsyncLocationFsxWindow(self._raw_client, self._server, self._auth)

    @cached_property
    def location_hdf(self) -> AsyncLocationHdf:
        return AsyncLocationHdf(self._raw_client, self._server, self._auth)

    @cached_property
    def location_nf(self) -> AsyncLocationNf:
        return AsyncLocationNf(self._raw_client, self._server, self._auth)

    @cached_property
    def location_object_storage(self) -> AsyncLocationObjectStorage:
        return AsyncLocationObjectStorage(self._raw_client, self._server, self._auth)

    @cached_property
    def location_smb(self) -> AsyncLocationSmb:
        return AsyncLocationSmb(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def task_execution(self) -> AsyncTaskExecution:
        return AsyncTaskExecution(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonDatasyncClient
