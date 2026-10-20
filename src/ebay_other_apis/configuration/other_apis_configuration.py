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
            "apiz.ebay.com",
    }
)


class OtherApisConfiguration:
    def __init__(
        self,
        identity_base_url: str | None = None,
        international_shipping_base_url: str | None = None,
        translation_base_url: str | None = None,
        vero_api_v2_base_url: str | None = None,
        vero_base_url: str | None = None,
        allowed_hosts: Iterable[str] | None = None,
        http_allowed_hosts: Iterable[str] | None = None,
    ) -> None:
        self.access_token: str | None = None
        self.default_request_options: RequestOptions = RequestOptions()
        self.allowed_hosts = set(allowed_hosts or ())
        self._http_allowed_hosts = set(http_allowed_hosts or ())

        self.identity_base_url = self._validate_host(identity_base_url or "https://apiz.ebay.com/commerce/identity/v1")
        self.international_shipping_base_url = self._validate_host(international_shipping_base_url or "https://api.ebay.com/sell/edelivery_international_shipping/v1")
        self.translation_base_url = self._validate_host(translation_base_url or "https://api.ebay.com/commerce/translation/v1_beta")
        self.vero_api_v2_base_url = self._validate_host(vero_api_v2_base_url or "https://api.ebay.com/commerce/vero/v2")
        self.vero_base_url = self._validate_host(vero_base_url or "https://api.ebay.com/commerce/vero/v1")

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
        return set(DEFAULT_ALLOWED_HOSTS) | self.allowed_hosts

    def get_identity_base_url(self) -> str:
        return self.identity_base_url

    def get_international_shipping_base_url(self) -> str:
        return self.international_shipping_base_url

    def get_translation_base_url(self) -> str:
        return self.translation_base_url

    def get_vero_api_v2_base_url(self) -> str:
        return self.vero_api_v2_base_url

    def get_vero_base_url(self) -> str:
        return self.vero_base_url

    def _validate_host(self, url: str) -> str:
        try:
            parsed = urlparse(url)
        except Exception as error:
            raise ValueError(f"Invalid URL: {url}") from error
        if parsed.scheme != "https" and not (
            parsed.scheme == "http" and parsed.hostname in self._http_allowed_hosts
        ):
            raise ValueError(f"URL must use https: {url}")
        if not parsed.hostname or parsed.hostname not in self.get_allowed_hosts():
            raise ValueError(f"URL host not in allowed list: {url}")
        return url

