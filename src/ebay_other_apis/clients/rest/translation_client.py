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
"""Typed Translation REST wrapper.

One method per operationId, delegating to the generated Kiota
`TranslationApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.other_apis_configuration import OtherApisConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.translation.translation_api_client import TranslationApiClient
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.translation.models.translate_request import TranslateRequest
    from ...generated_kiota.translation.models.translate_response import (
        TranslateResponse,
    )

class TranslationClient(KiotaRestClient):
    def __init__(self, kiota: TranslationApiClient, config: OtherApisConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def translate(
        self,
        body: "TranslateRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["TranslateResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.translate.post(body, request_configuration=config),
        )

