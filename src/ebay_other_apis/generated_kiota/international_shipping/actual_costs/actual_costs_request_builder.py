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

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ..models.error import Error
    from ..models.get_actual_cost_responses import GetActualCostResponses

class Actual_costsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /actual_costs
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Actual_costsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/actual_costs{?tracking_numbers*,trans_begin_time*,trans_end_time*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Actual_costsRequestBuilderGetQueryParameters]] = None) -> Optional[GetActualCostResponses]:
        """
        <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> This method is only available for Greater-China based sellers with an active eDIS account.</p></div><br>This method is used to retrieve the actual weight and cost for one or more packages based on the provided input criteria.<br><br>Responses can be filtered by the <b>tracking_numbers</b> query parameter. If this parameter is used, actual costs for each package associated with the provided tracking numbers are returned.<br><br>Alternatively, responses can be filtered by the <b>trans_begin_time</b> and <b>trans_end_time</b> query parameters. If these parameters are used, the actual costs of all packages created within this date range are returned.<br><br>Only one filtering method can be used per call.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetActualCostResponses]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "401": Error,
            "404": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.get_actual_cost_responses import GetActualCostResponses

        return await self.request_adapter.send_async(request_info, GetActualCostResponses, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Actual_costsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> This method is only available for Greater-China based sellers with an active eDIS account.</p></div><br>This method is used to retrieve the actual weight and cost for one or more packages based on the provided input criteria.<br><br>Responses can be filtered by the <b>tracking_numbers</b> query parameter. If this parameter is used, actual costs for each package associated with the provided tracking numbers are returned.<br><br>Alternatively, responses can be filtered by the <b>trans_begin_time</b> and <b>trans_end_time</b> query parameters. If these parameters are used, the actual costs of all packages created within this date range are returned.<br><br>Only one filtering method can be used per call.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> Actual_costsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Actual_costsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Actual_costsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Actual_costsRequestBuilderGetQueryParameters():
        """
        <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> This method is only available for Greater-China based sellers with an active eDIS account.</p></div><br>This method is used to retrieve the actual weight and cost for one or more packages based on the provided input criteria.<br><br>Responses can be filtered by the <b>tracking_numbers</b> query parameter. If this parameter is used, actual costs for each package associated with the provided tracking numbers are returned.<br><br>Alternatively, responses can be filtered by the <b>trans_begin_time</b> and <b>trans_end_time</b> query parameters. If these parameters are used, the actual costs of all packages created within this date range are returned.<br><br>Only one filtering method can be used per call.
        """
        # This query parameter specifies the tracking number(s) of the package(s) for which to retrieve the actual weight and cost. Tracking numbers are returned when creating packages through the <a href="/develop/api/sell/edelivery_international_shipping_api#sell-edelivery_international_shipping_api-package-createpackage">createPackage</a> method.<br><br>Up to 200 tracking numbers can be provided.<br><br><span class="tablenote"><b>Note:</b> This query parameter is required if <b>trans_begin_time</b> and <b>trans_end_time</b> is not provided.</span>
        tracking_numbers: Optional[str] = None

        # This query parameter specifies the start time of a transaction in UTC format.<br><br>If the the <b>trans_begin_time</b> and <b>trans_end_time</b> query parameters are used, the actual costs of all packages created within this date range are returned.<br><br><span class="tablenote"><b>Note:</b> This query parameter and <b>trans_end_time</b> are required if <b>tracking_numbers</b> is not provided.</span><br><b>Format</b>: <code>YYYY-MM-DDTHH:MM:SS.SSSZ</code>
        trans_begin_time: Optional[str] = None

        # This query parameter specifies ending time of a transaction in UTC format.<br><br>If the the <b>trans_begin_time</b> and <b>trans_end_time</b> query parameters are used, the actual costs of all packages created within this date range are returned.<br><br><span class="tablenote"><b>Note:</b> This query parameter and <b>trans_start_time</b> are required if <b>tracking_numbers</b> is not provided.</span><br><b>Format</b>: <code>YYYY-MM-DDTHH:MM:SS.SSSZ</code>
        trans_end_time: Optional[str] = None

    
    @dataclass
    class Actual_costsRequestBuilderGetRequestConfiguration(RequestConfiguration[Actual_costsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

