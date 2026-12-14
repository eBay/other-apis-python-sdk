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
"""Typed GraphQL client wrapping ariadne-codegen output."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Optional, TypeVar

import httpx

from ...configuration.other_apis_configuration import OtherApisConfiguration
from ...configuration.request_options import RequestOptions
from ...configuration.token_context import TokenContext, resolve_access_token
from ...exceptions.graphql_exception import GraphQLException
from ...generated.graphql_client import OtherApisGraphQLGeneratedClient, User
from ...generated.graphql_client.exceptions import (
    GraphQLClientGraphQLMultiError,
    GraphQLClientHttpError,
)
from .dynamic_graphql_client import DynamicGraphQLClient
from .json_types import JSONValue

T = TypeVar("T")


class OtherApisGraphQLClient:
    def __init__(
        self,
        dynamic: DynamicGraphQLClient,
        config: OtherApisConfiguration,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self._dynamic = dynamic
        self._config = config
        self._owns_http_client = http_client is None
        self._url = config.get_graphql_base_url()
        self._client = OtherApisGraphQLGeneratedClient(
            url=self._url,
            http_client=http_client  # type: ignore[arg-type]
            or httpx.AsyncClient(
                timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
                verify=True,
            ),
        )

    async def _run(
        self,
        call: Callable[[dict[str, str]], Awaitable[T]],
        *,
        access_token: Optional[str],
        request_options: Optional[RequestOptions],
    ) -> T:
        token = resolve_access_token(access_token, self._config.get_access_token())
        if not self._config.is_trusted_url(self._url):
            raise ValueError(
                "graphql_base_url is not trusted: it must use https, or http on a loopback host, "
                f"and its host must be in allowed_hosts: {self._url}"
            )
        headers = httpx.Headers(self._config.get_default_request_options().get_headers())
        if request_options is not None:
            headers.update(request_options.get_headers())
        headers["Authorization"] = f"Bearer {token}"
        try:
            if access_token is not None:
                with TokenContext.run_with(access_token):
                    return await call(dict(headers))
            return await call(dict(headers))
        except GraphQLClientGraphQLMultiError as exc:
            raise GraphQLException([str(err) for err in exc.errors]) from exc
        except GraphQLClientHttpError as exc:
            raise GraphQLException([f"GraphQL HTTP {exc.status_code}"]) from exc

    async def user(
        self,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> User:
        return await self._run(
            lambda headers: self._client.user(
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def execute_raw_unsafe(
        self,
        query: str,
        variables: dict[str, JSONValue] | None = None,
        access_token: str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JSONValue:
        """Execute an arbitrary GraphQL query or mutation (escape hatch).

        WARNING — GraphQL injection risk. Never interpolate user-supplied input
        directly into the query string. Always pass dynamic values via
        variables so the server handles escaping. This method is
        intentionally unsafe and untyped; prefer the generated operations when
        they cover the query.
        """
        return await self._dynamic.execute(query, variables, access_token, request_options)

    async def aclose(self) -> None:
        if self._owns_http_client:
            await self._client.http_client.aclose()

