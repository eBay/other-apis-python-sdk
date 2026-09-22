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
from kiota_abstractions.api_client_builder import enable_backing_store_for_serialization_writer_factory, register_default_deserializer, register_default_serializer
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.serialization import ParseNodeFactoryRegistry, SerializationWriterFactoryRegistry
from kiota_serialization_form.form_parse_node_factory import FormParseNodeFactory
from kiota_serialization_form.form_serialization_writer_factory import FormSerializationWriterFactory
from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory
from kiota_serialization_json.json_serialization_writer_factory import JsonSerializationWriterFactory
from kiota_serialization_multipart.multipart_serialization_writer_factory import MultipartSerializationWriterFactory
from kiota_serialization_text.text_parse_node_factory import TextParseNodeFactory
from kiota_serialization_text.text_serialization_writer_factory import TextSerializationWriterFactory
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .actual_costs.actual_costs_request_builder import Actual_costsRequestBuilder
    from .address_preference.address_preference_request_builder import Address_preferenceRequestBuilder
    from .agents.agents_request_builder import AgentsRequestBuilder
    from .battery_qualifications.battery_qualifications_request_builder import Battery_qualificationsRequestBuilder
    from .bundle.bundle_request_builder import BundleRequestBuilder
    from .complaint.complaint_request_builder import ComplaintRequestBuilder
    from .consign_preference.consign_preference_request_builder import Consign_preferenceRequestBuilder
    from .cpsc_profiles.cpsc_profiles_request_builder import Cpsc_profilesRequestBuilder
    from .dropoff_sites.dropoff_sites_request_builder import Dropoff_sitesRequestBuilder
    from .handover_sheet.handover_sheet_request_builder import Handover_sheetRequestBuilder
    from .labels.labels_request_builder import LabelsRequestBuilder
    from .package.package_request_builder import PackageRequestBuilder
    from .services.services_request_builder import ServicesRequestBuilder
    from .tracking.tracking_request_builder import TrackingRequestBuilder

class InternationalShippingApiClient(BaseRequestBuilder):
    """
    The main entry point of the SDK, exposes the configuration and the fluent API.
    """
    def __init__(self,request_adapter: RequestAdapter) -> None:
        """
        Instantiates a new InternationalShippingApiClient and sets the default values.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        if request_adapter is None:
            raise TypeError("request_adapter cannot be null.")
        super().__init__(request_adapter, "{+baseurl}", None)
        register_default_serializer(JsonSerializationWriterFactory)
        register_default_serializer(TextSerializationWriterFactory)
        register_default_serializer(FormSerializationWriterFactory)
        register_default_serializer(MultipartSerializationWriterFactory)
        register_default_deserializer(JsonParseNodeFactory)
        register_default_deserializer(TextParseNodeFactory)
        register_default_deserializer(FormParseNodeFactory)
        if not self.request_adapter.base_url:
            self.request_adapter.base_url = "https://api.ebay.com{basePath}"
        self.path_parameters["base_url"] = self.request_adapter.base_url
    
    @property
    def actual_costs(self) -> Actual_costsRequestBuilder:
        """
        The actual_costs property
        """
        from .actual_costs.actual_costs_request_builder import Actual_costsRequestBuilder

        return Actual_costsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def address_preference(self) -> Address_preferenceRequestBuilder:
        """
        The address_preference property
        """
        from .address_preference.address_preference_request_builder import Address_preferenceRequestBuilder

        return Address_preferenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def agents(self) -> AgentsRequestBuilder:
        """
        The agents property
        """
        from .agents.agents_request_builder import AgentsRequestBuilder

        return AgentsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def battery_qualifications(self) -> Battery_qualificationsRequestBuilder:
        """
        The battery_qualifications property
        """
        from .battery_qualifications.battery_qualifications_request_builder import Battery_qualificationsRequestBuilder

        return Battery_qualificationsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bundle(self) -> BundleRequestBuilder:
        """
        The bundle property
        """
        from .bundle.bundle_request_builder import BundleRequestBuilder

        return BundleRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def complaint(self) -> ComplaintRequestBuilder:
        """
        The complaint property
        """
        from .complaint.complaint_request_builder import ComplaintRequestBuilder

        return ComplaintRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def consign_preference(self) -> Consign_preferenceRequestBuilder:
        """
        The consign_preference property
        """
        from .consign_preference.consign_preference_request_builder import Consign_preferenceRequestBuilder

        return Consign_preferenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def cpsc_profiles(self) -> Cpsc_profilesRequestBuilder:
        """
        The cpsc_profiles property
        """
        from .cpsc_profiles.cpsc_profiles_request_builder import Cpsc_profilesRequestBuilder

        return Cpsc_profilesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def dropoff_sites(self) -> Dropoff_sitesRequestBuilder:
        """
        The dropoff_sites property
        """
        from .dropoff_sites.dropoff_sites_request_builder import Dropoff_sitesRequestBuilder

        return Dropoff_sitesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def handover_sheet(self) -> Handover_sheetRequestBuilder:
        """
        The handover_sheet property
        """
        from .handover_sheet.handover_sheet_request_builder import Handover_sheetRequestBuilder

        return Handover_sheetRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def labels(self) -> LabelsRequestBuilder:
        """
        The labels property
        """
        from .labels.labels_request_builder import LabelsRequestBuilder

        return LabelsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def package(self) -> PackageRequestBuilder:
        """
        The package property
        """
        from .package.package_request_builder import PackageRequestBuilder

        return PackageRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def services(self) -> ServicesRequestBuilder:
        """
        The services property
        """
        from .services.services_request_builder import ServicesRequestBuilder

        return ServicesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def tracking(self) -> TrackingRequestBuilder:
        """
        The tracking property
        """
        from .tracking.tracking_request_builder import TrackingRequestBuilder

        return TrackingRequestBuilder(self.request_adapter, self.path_parameters)
    

