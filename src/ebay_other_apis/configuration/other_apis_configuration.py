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
"""SDK configuration for Other APIs."""

from __future__ import annotations

from collections.abc import Iterable
from urllib.parse import urlparse

from .request_options import RequestOptions

DEFAULT_ALLOWED_HOSTS = frozenset(
    {
            "api.ebay.com",
            "api.sandbox.ebay.com",
            "apiz.ebay.com",
            "apiz.sandbox.ebay.com",
            "graphqlapi.sandbox.ebay.com",
    }
)

# Hosts that may use plain http, for example a local mock server. They must still be allowed hosts.
LOOPBACK_HOSTS = frozenset({"127.0.0.1", "::1", "localhost"})


def _normalize_host(host: str) -> str:
    """Lowercase host and remove IPv6 brackets."""
    lower = host.lower()
    return lower[1:-1] if lower.startswith("[") and lower.endswith("]") else lower


class OtherApisConfiguration:
    def __init__(
        self,
        identity_base_url: str | None = None,
        international_shipping_base_url: str | None = None,
        translation_base_url: str | None = None,
        vero_api_v2_base_url: str | None = None,
        graphql_base_url: str | None = None,
        allowed_hosts: Iterable[str] | None = None,
    ) -> None:
        self.access_token: str | None = None
        self.default_request_options: RequestOptions = RequestOptions()
        self.allowed_hosts = set(allowed_hosts or ())

        self.identity_base_url = self._validate_host(identity_base_url or "https://apiz.ebay.com/commerce/identity/v1")
        self.international_shipping_base_url = self._validate_host(international_shipping_base_url or "https://api.ebay.com/sell/edelivery_international_shipping/v1")
        self.translation_base_url = self._validate_host(translation_base_url or "https://api.ebay.com/commerce/translation/v1_beta")
        self.vero_api_v2_base_url = self._validate_host(vero_api_v2_base_url or "https://api.ebay.com/commerce/vero/v2")
        self.graphql_base_url = self._validate_host(graphql_base_url or "https://api.ebay.com/graphql")

    def __repr__(self) -> str:
        token = "[REDACTED]" if self.access_token else None
        return f"OtherApisConfiguration(access_token={token!r})"

    def set_access_token(self, token: str) -> None:
        self.access_token = token

    def get_access_token(self) -> str | None:
        return self.access_token

    def get_default_request_options(self) -> RequestOptions:
        return self.default_request_options

    def get_allowed_hosts(self) -> set[str]:
        """Allowed hosts, lowercased and without IPv6 brackets, as Kiota and is_trusted_url compare them."""
        return {_normalize_host(host) for host in DEFAULT_ALLOWED_HOSTS | self.allowed_hosts}

    def get_identity_base_url(self) -> str:
        return self.identity_base_url

    def get_international_shipping_base_url(self) -> str:
        return self.international_shipping_base_url

    def get_translation_base_url(self) -> str:
        return self.translation_base_url

    def get_vero_api_v2_base_url(self) -> str:
        return self.vero_api_v2_base_url

    def get_graphql_base_url(self) -> str:
        return self.graphql_base_url

    def set_graphql_base_url(self, url: str) -> None:
        self.graphql_base_url = self._validate_host(url)

    def is_trusted_url(self, url: str) -> bool:
        """True when url uses an allowed host and https, or http on a loopback host."""
        return self._untrusted_reason(url) is None

    def _untrusted_reason(self, url: str) -> str | None:
        try:
            parsed = urlparse(url)
            hostname = parsed.hostname
        except ValueError:
            return "URL is invalid"
        if hostname is None:
            return "URL has no host"
        host = _normalize_host(hostname)
        scheme = parsed.scheme.lower()
        if scheme != "https" and not (scheme == "http" and host in LOOPBACK_HOSTS):
            return "URL must use https, or http on a loopback host"
        if host not in self.get_allowed_hosts():
            return f"Host {host} is not trusted; add it to allowed_hosts to send the access token there"
        return None

    def _validate_host(self, url: str) -> str:
        problem = self._untrusted_reason(url)
        if problem is not None:
            raise ValueError(f"{problem}: {url}")
        return url

