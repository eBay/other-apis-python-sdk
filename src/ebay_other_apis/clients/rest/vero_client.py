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
"""Typed Vero REST wrapper.

One method per operationId, delegating to the generated Kiota
`VeroApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.other_apis_configuration import OtherApisConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.vero.vero_api_client import VeroApiClient
from ...generated_kiota.vero.vero_report.item.with_vero_report_item_request_builder import (
    WithVero_report_ItemRequestBuilder,
)
from ...generated_kiota.vero.vero_report_items.vero_report_items_request_builder import (
    Vero_report_itemsRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.vero.models.report_status_response import (
        ReportStatusResponse,
    )
    from ...generated_kiota.vero.models.vero_reason_code_detail_response import (
        VeroReasonCodeDetailResponse,
    )
    from ...generated_kiota.vero.models.vero_reason_code_response import (
        VeroReasonCodeResponse,
    )
    from ...generated_kiota.vero.models.vero_report_items_request import (
        VeroReportItemsRequest,
    )
    from ...generated_kiota.vero.models.vero_report_items_response import (
        VeroReportItemsResponse,
    )
    from ...generated_kiota.vero.models.vero_report_status_response import (
        VeroReportStatusResponse,
    )

class VeroClient(KiotaRestClient):
    def __init__(self, kiota: VeroApiClient, config: OtherApisConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_vero_reason_code(
        self,
        vero_reason_code_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["VeroReasonCodeResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.vero_reason_code.by_vero_reason_code_id(vero_reason_code_id).get(request_configuration=config),
        )

    async def get_vero_reason_codes(
        self,
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["VeroReasonCodeDetailResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.vero_reason_code.get(request_configuration=config),
        )

    async def create_vero_report(
        self,
        body: "VeroReportItemsRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["VeroReportItemsResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.vero_report.post(body, request_configuration=config),
        )

    async def get_vero_report(
        self,
        vero_report_id: str,
        *,
        include_item_details: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ReportStatusResponse"]:
        query_parameters = WithVero_report_ItemRequestBuilder.WithVero_report_ItemRequestBuilderGetQueryParameters(include_item_details=include_item_details)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.vero_report.by_vero_report_id(vero_report_id).get(request_configuration=config),
        )

    async def get_vero_report_items(
        self,
        *,
        filter: Optional[str] = None,
        item_id: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["VeroReportStatusResponse"]:
        query_parameters = Vero_report_itemsRequestBuilder.Vero_report_itemsRequestBuilderGetQueryParameters(filter=filter, item_id=item_id, limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.vero_report_items.get(request_configuration=config),
        )

