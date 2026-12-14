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
"""Dynamic GraphQL client — escape hatch, no compile-time typing.

WARNING — GraphQL injection risk. Never interpolate user-supplied input
directly into the query string. Always pass dynamic values via variables
so the server handles escaping.
"""

from __future__ import annotations

from typing import cast

import httpx

from ...configuration.other_apis_configuration import (
    OtherApisConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...configuration.token_context import resolve_access_token
from ...exceptions.graphql_exception import GraphQLException
from ...exceptions.other_apis_exception import OtherApisException
from .json_types import JSONValue


class DynamicGraphQLClient:
    def __init__(self, config: OtherApisConfiguration) -> None:
        self._config = config

    async def execute(
        self,
        query: str,
        variables: dict[str, JSONValue] | None = None,
        access_token: str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JSONValue:
        """Execute an arbitrary GraphQL query or mutation.

        WARNING — GraphQL injection risk. Never interpolate user-supplied input
        directly into ``query``. Always pass dynamic values via ``variables``
        so the server handles escaping.
        """
        token = resolve_access_token(access_token, self._config.get_access_token())
        url = self._config.get_graphql_base_url()
        if not self._config.is_trusted_url(url):
            raise ValueError(
                "graphql_base_url is not trusted: it must use https, or http on a loopback host, "
                f"and its host must be in allowed_hosts: {url}"
            )

        headers = {
            "Content-Type": "application/json",
            **self._config.get_default_request_options().get_headers(),
        }
        if request_options is not None:
            headers.update(request_options.get_headers())
        headers["Authorization"] = f"Bearer {token}"

        async with httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            verify=True,
        ) as client:
            response = await client.post(
                url,
                json={"query": query, "variables": variables or {}},
                headers=headers,
            )

        if response.status_code < 200 or response.status_code >= 300:
            raise OtherApisException(
                f"GraphQL HTTP {response.status_code}: {response.text}"
            )

        payload = cast(JSONValue, response.json())
        if not isinstance(payload, dict):
            raise GraphQLException(["Expected a GraphQL response object"])
        errors = payload.get("errors")
        if errors:
            if not isinstance(errors, list):
                raise GraphQLException(["Expected a GraphQL errors array"])
            messages: list[str] = []
            for error in errors:
                if not isinstance(error, dict) or not isinstance(error.get("message"), str):
                    raise GraphQLException(["Expected a GraphQL error message"])
                message = error["message"]
                if isinstance(message, str):
                    messages.append(message)
            raise GraphQLException(messages)
        return payload.get("data")
