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
"""Typed Vero Api V2 REST wrapper.

One method per operationId, delegating to the generated Kiota
`VeroApiV2ApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.other_apis_configuration import OtherApisConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.vero_api_v2.vero_api_v2_api_client import VeroApiV2ApiClient
from ...generated_kiota.vero_api_v2.vero_report.item.with_vero_report_item_request_builder import (
    WithVero_report_ItemRequestBuilder,
)
from ...generated_kiota.vero_api_v2.vero_report_items.vero_report_items_request_builder import (
    Vero_report_itemsRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.vero_api_v2.models.report_vero_violation_request import (
        ReportVeroViolationRequest,
    )
    from ...generated_kiota.vero_api_v2.models.report_vero_violation_response import (
        ReportVeroViolationResponse,
    )
    from ...generated_kiota.vero_api_v2.models.vero_reason_code import VeroReasonCode
    from ...generated_kiota.vero_api_v2.models.vero_reason_code_detail_response import (
        VeroReasonCodeDetailResponse,
    )
    from ...generated_kiota.vero_api_v2.models.vero_report import VeroReport
    from ...generated_kiota.vero_api_v2.models.vero_report_status_response import (
        VeroReportStatusResponse,
    )

class VeroApiV2Client(KiotaRestClient):
    def __init__(self, kiota: VeroApiV2ApiClient, config: OtherApisConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_vero_reason_code(
        self,
        vero_reason_code_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["VeroReasonCode"]:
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

    async def report_vero_violations(
        self,
        body: "ReportVeroViolationRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ReportVeroViolationResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.report_vero_violations.post(body, request_configuration=config),
        )

    async def get_vero_report(
        self,
        vero_report_id: str,
        *,
        include_report_details: Optional[bool] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["VeroReport"]:
        query_parameters = WithVero_report_ItemRequestBuilder.WithVero_report_ItemRequestBuilderGetQueryParameters(include_report_details=include_report_details)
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
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["VeroReportStatusResponse"]:
        query_parameters = Vero_report_itemsRequestBuilder.Vero_report_itemsRequestBuilderGetQueryParameters(filter=filter, item_id=item_id, limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.vero_report_items.get(request_configuration=config),
        )

