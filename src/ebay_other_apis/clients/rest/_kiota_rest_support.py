# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Shared helpers for typed REST wrappers over generated Kiota clients."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Literal, Optional, Protocol, TypeVar, Union, overload

from kiota_abstractions.api_error import APIError
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.headers_collection import HeadersCollection
from kiota_abstractions.multipart_body import MultipartBody

from ...configuration.other_apis_configuration import (
    OtherApisConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...configuration.token_context import TokenContext
from ...exceptions.other_apis_exception import OtherApisException

T = TypeVar("T")
Q = TypeVar("Q")
R = TypeVar("R", covariant=True)
SendT = TypeVar("SendT")


class KiotaRequestAdapter(Protocol):
    """Narrow Kiota adapter methods wrappers actually call."""

    async def send_primitive_async(
        self,
        request_info: KiotaRequestInformation,
        response_type: Literal["bytes"],
        error_map: Optional[dict[str, type[object]]],
    ) -> Optional[bytes]: ...

    async def send_no_response_content_async(
        self,
        request_info: KiotaRequestInformation,
        error_map: Optional[dict[str, type[object]]],
    ) -> None: ...

    async def send_async(
        self,
        request_info: KiotaRequestInformation,
        parsable_factory: type[SendT],
        error_map: Optional[dict[str, type[object]]],
    ) -> Optional[SendT]: ...


class KiotaRequestInformation(Protocol):
    def set_stream_content(self, value: bytes) -> None: ...

    def set_content_from_parsable(
        self,
        request_adapter: KiotaRequestAdapter,
        content_type: str,
        parsable: MultipartBody[bytes],
    ) -> None: ...


class KiotaClientTransport(Protocol):
    @property
    def request_adapter(self) -> KiotaRequestAdapter: ...


class KiotaMultipartPoster(Protocol[R]):
    """Kiota omits MultipartBody's type argument; this supplies it."""

    async def post(
        self,
        body: MultipartBody[bytes],
        request_configuration: Optional[RequestConfiguration[QueryParameters]] = None,
    ) -> R: ...


class KiotaRestClient:
    def __init__(self, config: OtherApisConfiguration) -> None:
        self._config = config

    def _merged_headers(
        self,
        request_options: RequestOptions | None,
        extra_headers: dict[str, str] | None = None,
    ) -> dict[str, str]:
        headers = dict(self._config.get_default_request_options().get_headers())
        if request_options is not None:
            headers.update(request_options.get_headers())
        if extra_headers is not None:
            headers.update(extra_headers)
        return headers

    @overload
    def _request_configuration(
        self,
        request_options: RequestOptions | None = None,
        query_parameters: None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> RequestConfiguration[QueryParameters]: ...

    @overload
    def _request_configuration(
        self,
        request_options: RequestOptions | None,
        query_parameters: Q,
        extra_headers: dict[str, str] | None = None,
    ) -> RequestConfiguration[Q]: ...

    def _request_configuration(
        self,
        request_options: RequestOptions | None = None,
        query_parameters: Q | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> Union[RequestConfiguration[Q], RequestConfiguration[QueryParameters]]:
        headers = HeadersCollection()
        for name, value in self._merged_headers(request_options, extra_headers).items():
            headers.try_add(name, value)
        if query_parameters is not None:
            return RequestConfiguration[Q](headers=headers, query_parameters=query_parameters)
        return RequestConfiguration[QueryParameters](headers=headers)

    async def _run(
        self,
        access_token: str | None,
        op: Callable[[], Awaitable[T]],
    ) -> T:
        try:
            if access_token is None:
                return await op()
            with TokenContext.run_with(access_token):
                return await op()
        except APIError as exc:
            raise OtherApisException(str(exc), exc) from exc
