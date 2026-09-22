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
    from ..models.report_vero_violation_request import ReportVeroViolationRequest
    from ..models.report_vero_violation_response import ReportVeroViolationResponse

class Report_vero_violationsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /report_vero_violations
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Report_vero_violationsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/report_vero_violations", path_parameters)
    
    async def post(self,body: ReportVeroViolationRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[ReportVeroViolationResponse]:
        """
        <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> You must be a member of the Verified Rights Owner (VeRO) Program to use this call.</p></div><br>This method can be used to report a violation for an item that allegedly infringes on your copyright, trademark, or other intellectual property rights.<br><br><span class="tablenote"><b>Note:</b> Reporting for shoppable videos will be available in a future release. Live events can only be reported using the VeRO reason code <b>9731</b>.</span><br>The request body must include <b>reporterId</b> (the submitting entity's VeRO account identifier), <b>rightsOwnerId</b> (the ID of the Rights Owner from the VeRO Portal), a <b>reportViolations</b> array (with the <b>itemId</b> for each reported item), the <b>veroReasonCodeId</b> of the claimed infringement, and the <b>reportType</b> identifying the kind of content being reported.<br><br>You can report one or more items at a time using this method. A maximum of 150 violations can be reported using this method.
        param body: This type defines the request fields used in the <b>reportVeroViolation</b> method.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ReportVeroViolationResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "403": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.report_vero_violation_response import ReportVeroViolationResponse

        return await self.request_adapter.send_async(request_info, ReportVeroViolationResponse, error_mapping)
    
    def to_post_request_information(self,body: ReportVeroViolationRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> You must be a member of the Verified Rights Owner (VeRO) Program to use this call.</p></div><br>This method can be used to report a violation for an item that allegedly infringes on your copyright, trademark, or other intellectual property rights.<br><br><span class="tablenote"><b>Note:</b> Reporting for shoppable videos will be available in a future release. Live events can only be reported using the VeRO reason code <b>9731</b>.</span><br>The request body must include <b>reporterId</b> (the submitting entity's VeRO account identifier), <b>rightsOwnerId</b> (the ID of the Rights Owner from the VeRO Portal), a <b>reportViolations</b> array (with the <b>itemId</b> for each reported item), the <b>veroReasonCodeId</b> of the claimed infringement, and the <b>reportType</b> identifying the kind of content being reported.<br><br>You can report one or more items at a time using this method. A maximum of 150 violations can be reported using this method.
        param body: This type defines the request fields used in the <b>reportVeroViolation</b> method.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> Report_vero_violationsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Report_vero_violationsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Report_vero_violationsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Report_vero_violationsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

