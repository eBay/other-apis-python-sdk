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
    from ..models.add_package_request import AddPackageRequest
    from ..models.add_package_responses import AddPackageResponses
    from ..models.error import Error
    from .bulk_cancel_packages.bulk_cancel_packages_request_builder import Bulk_cancel_packagesRequestBuilder
    from .bulk_confirm_packages.bulk_confirm_packages_request_builder import Bulk_confirm_packagesRequestBuilder
    from .bulk_delete_packages.bulk_delete_packages_request_builder import Bulk_delete_packagesRequestBuilder
    from .item.order_line_item_item_request_builder import Order_line_item_ItemRequestBuilder

class PackageRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /package
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new PackageRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/package", path_parameters)
    
    def by_order_line_item_id(self,order_line_item_id: str) -> Order_line_item_ItemRequestBuilder:
        """
        Gets an item from the ebay_other_apis.generated_kiota.international_shipping.package.item collection
        param order_line_item_id: This path parameter specifies the unique identifier of the package being retrieved.<br><br>This ID value is returned when creating a package through the <a href="/develop/api/sell/edelivery_international_shipping_api#sell-edelivery_international_shipping_api-package-createpackage">createPackage</a> method.
        Returns: Order_line_item_ItemRequestBuilder
        """
        if order_line_item_id is None:
            raise TypeError("order_line_item_id cannot be null.")
        from .item.order_line_item_item_request_builder import Order_line_item_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["order_line_item_%2Did"] = order_line_item_id
        return Order_line_item_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def post(self,body: AddPackageRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[AddPackageResponses]:
        """
        <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> This method is only available for Greater-China based sellers with an active eDIS account.</p></div><br>This method can be used to create a package for an order.<br><br>To create a package, the package's shipping information, such as the dimensions, weight, ship from, and ship to address, as well as information about the item(s) it contains must be specified in the request.<br><br>If the call is successful, the <b>packageId</b> and tracking number for the newly created package will be returned.<br><br><span class="tablenote"><b>Note:</b> Sellers should keep track of the returned <b>packageId</b>, as there is no programmatic way to retrieve this value at this time.</span>
        param body: This type defines the request container used in the <b>createPackage</b> method.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[AddPackageResponses]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "401": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.add_package_responses import AddPackageResponses

        return await self.request_adapter.send_async(request_info, AddPackageResponses, error_mapping)
    
    def to_post_request_information(self,body: AddPackageRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> This method is only available for Greater-China based sellers with an active eDIS account.</p></div><br>This method can be used to create a package for an order.<br><br>To create a package, the package's shipping information, such as the dimensions, weight, ship from, and ship to address, as well as information about the item(s) it contains must be specified in the request.<br><br>If the call is successful, the <b>packageId</b> and tracking number for the newly created package will be returned.<br><br><span class="tablenote"><b>Note:</b> Sellers should keep track of the returned <b>packageId</b>, as there is no programmatic way to retrieve this value at this time.</span>
        param body: This type defines the request container used in the <b>createPackage</b> method.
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
    
    def with_url(self,raw_url: str) -> PackageRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: PackageRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return PackageRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def bulk_cancel_packages(self) -> Bulk_cancel_packagesRequestBuilder:
        """
        The bulk_cancel_packages property
        """
        from .bulk_cancel_packages.bulk_cancel_packages_request_builder import Bulk_cancel_packagesRequestBuilder

        return Bulk_cancel_packagesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_confirm_packages(self) -> Bulk_confirm_packagesRequestBuilder:
        """
        The bulk_confirm_packages property
        """
        from .bulk_confirm_packages.bulk_confirm_packages_request_builder import Bulk_confirm_packagesRequestBuilder

        return Bulk_confirm_packagesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_delete_packages(self) -> Bulk_delete_packagesRequestBuilder:
        """
        The bulk_delete_packages property
        """
        from .bulk_delete_packages.bulk_delete_packages_request_builder import Bulk_delete_packagesRequestBuilder

        return Bulk_delete_packagesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class PackageRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

