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
"""Main facade for the Other APIs SDK."""

from __future__ import annotations

from typing import TypeVar

import httpx
from kiota_abstractions.authentication.base_bearer_token_authentication_provider import (
    BaseBearerTokenAuthenticationProvider,
)
from kiota_http.httpx_request_adapter import HttpxRequestAdapter

from .clients.graphql.dynamic_graphql_client import DynamicGraphQLClient
from .clients.graphql.other_apis_graphql_client import OtherApisGraphQLClient
from .clients.rest.identity_client import IdentityClient
from .clients.rest.international_shipping_client import InternationalShippingClient
from .clients.rest.translation_client import TranslationClient
from .clients.rest.vero_api_v2_client import VeroApiV2Client
from .configuration.kiota_auth_provider import KiotaAuthProvider
from .configuration.other_apis_configuration import (
    OtherApisConfiguration,
)
from .generated_kiota.identity.identity_api_client import IdentityApiClient
from .generated_kiota.international_shipping.international_shipping_api_client import (
    InternationalShippingApiClient,
)
from .generated_kiota.translation.translation_api_client import TranslationApiClient
from .generated_kiota.vero_api_v2.vero_api_v2_api_client import VeroApiV2ApiClient

T = TypeVar("T", IdentityApiClient, InternationalShippingApiClient, TranslationApiClient, VeroApiV2ApiClient)


class OtherApisClient:
    def __init__(self, config: OtherApisConfiguration | None = None) -> None:
        if config is None:
            config = OtherApisConfiguration()
        self.configuration = config

        self._rest_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=True,
        )

        auth = BaseBearerTokenAuthenticationProvider(KiotaAuthProvider(config))
        self.identity = IdentityClient(
            self._create_kiota_client(IdentityApiClient, auth, config.get_identity_base_url()), config
        )
        self.international_shipping = InternationalShippingClient(
            self._create_kiota_client(InternationalShippingApiClient, auth, config.get_international_shipping_base_url()), config
        )
        self.translation = TranslationClient(
            self._create_kiota_client(TranslationApiClient, auth, config.get_translation_base_url()), config
        )
        self.vero_api_v2 = VeroApiV2Client(
            self._create_kiota_client(VeroApiV2ApiClient, auth, config.get_vero_api_v2_base_url()), config
        )
        dynamic = DynamicGraphQLClient(config)
        self._graphql_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=True,
        )
        self.graphql: OtherApisGraphQLClient = OtherApisGraphQLClient(
            dynamic,
            config,
            http_client=self._graphql_http_client,
        )

    def _create_kiota_client(
        self,
        client_type: type[T],
        auth: BaseBearerTokenAuthenticationProvider,
        base_url: str,
    ) -> T:
        adapter = HttpxRequestAdapter(auth, base_url=base_url, http_client=self._rest_http_client)
        adapter.base_url = base_url
        client = client_type(adapter)
        client.path_parameters["base_url"] = base_url
        return client


    async def aclose(self) -> None:
        await self._rest_http_client.aclose()
        await self._graphql_http_client.aclose()

    async def close(self) -> None:
        await self.aclose()

