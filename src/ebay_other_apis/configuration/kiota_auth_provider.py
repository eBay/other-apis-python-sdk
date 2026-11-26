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
"""Bearer token provider for Kiota request adapters.

Per-call TokenContext wins; OtherApisConfiguration.access_token is the fallback.
"""

from __future__ import annotations

from kiota_abstractions.authentication.access_token_provider import AccessTokenProvider
from kiota_abstractions.authentication.allowed_hosts_validator import (
    AllowedHostsValidator,
)

from .other_apis_configuration import OtherApisConfiguration
from .token_context import TokenContext


class KiotaAuthProvider(AccessTokenProvider):
    def __init__(self, config: OtherApisConfiguration) -> None:
        self._config = config

    def get_authorization_token_sync(self) -> str:
        token = TokenContext.get() or self._config.get_access_token()
        if not token:
            raise RuntimeError(
                "No access token. Pass access_token per-call or set "
                "OtherApisConfiguration.access_token."
            )
        return token

    async def get_authorization_token(
        self,
        uri: str,
        additional_authentication_context: dict[str, object] | None = None,
    ) -> str:
        _ = additional_authentication_context
        # Never hand the token to a host outside the trusted list, or over plain http off loopback.
        if not self._config.is_trusted_url(uri):
            return ""
        return self.get_authorization_token_sync()

    def get_allowed_hosts_validator(self) -> AllowedHostsValidator:
        return AllowedHostsValidator(list(self._config.get_allowed_hosts()))
