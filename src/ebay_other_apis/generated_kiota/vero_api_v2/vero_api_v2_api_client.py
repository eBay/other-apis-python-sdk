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
    from .report_vero_violations.report_vero_violations_request_builder import Report_vero_violationsRequestBuilder
    from .vero_reason_code.vero_reason_code_request_builder import Vero_reason_codeRequestBuilder
    from .vero_report.vero_report_request_builder import Vero_reportRequestBuilder
    from .vero_report_items.vero_report_items_request_builder import Vero_report_itemsRequestBuilder

class VeroApiV2ApiClient(BaseRequestBuilder):
    """
    The main entry point of the SDK, exposes the configuration and the fluent API.
    """
    def __init__(self,request_adapter: RequestAdapter) -> None:
        """
        Instantiates a new VeroApiV2ApiClient and sets the default values.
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
    def report_vero_violations(self) -> Report_vero_violationsRequestBuilder:
        """
        The report_vero_violations property
        """
        from .report_vero_violations.report_vero_violations_request_builder import Report_vero_violationsRequestBuilder

        return Report_vero_violationsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def vero_reason_code(self) -> Vero_reason_codeRequestBuilder:
        """
        The vero_reason_code property
        """
        from .vero_reason_code.vero_reason_code_request_builder import Vero_reason_codeRequestBuilder

        return Vero_reason_codeRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def vero_report(self) -> Vero_reportRequestBuilder:
        """
        The vero_report property
        """
        from .vero_report.vero_report_request_builder import Vero_reportRequestBuilder

        return Vero_reportRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def vero_report_items(self) -> Vero_report_itemsRequestBuilder:
        """
        The vero_report_items property
        """
        from .vero_report_items.vero_report_items_request_builder import Vero_report_itemsRequestBuilder

        return Vero_report_itemsRequestBuilder(self.request_adapter, self.path_parameters)
    

