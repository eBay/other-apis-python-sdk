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
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .directions_responses import DirectionsResponses
    from .incoterm_enum import IncotermEnum

@dataclass
class ServiceInfoResponses(AdditionalDataHolder, Parsable):
    """
    This type specifies the shipping service information.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Basic shipping service information in English.
    description_en: Optional[str] = None
    # Basic shipping service information in traditional Chinese.
    description_hk: Optional[str] = None
    # Basic shipping service information in Japanese.
    description_jp: Optional[str] = None
    # Basic shipping service information in simplified Chinese.
    description_zh: Optional[str] = None
    # This array lists includes all Ship From/Ship To combinations that the service supports. It also includes the type of batteries that may be shipping using the shipping service.
    directions: Optional[list[DirectionsResponses]] = None
    # The incoterm information associated with the the shipping service.<br><br><b>Supported values</b>:<ul><li><code>DDP</code></li><li><code>DDU</code></li></ul>
    incoterm: Optional[IncotermEnum] = None
    # This value indicates the maximum length (in centimeters) of the shipping package that the shipping service allows.<br><br><span class="tablenote"><b>Note:</b> This field is always returned, but will show as null or have an empty value if not defined/applicable.</span>
    max_length: Optional[float] = None
    # This value indicates the total maximum value of the length, width, and height of the package.<br><br><span class="tablenote"><b>Note:</b> This field is always returned, but will show as null or have an empty value if not defined/applicable.</span>
    max_total_length: Optional[float] = None
    # This value indicates the maximum weight (in grams) of the shipping package that the shipping service allows.<br><br><span class="tablenote"><b>Note:</b> This field is always returned, but will show as null or have an empty value if not defined/applicable.</span>
    max_weight: Optional[float] = None
    # The shipping service name in English
    name_en: Optional[str] = None
    # The shipping service name in traditional Chinese
    name_hk: Optional[str] = None
    # The shipping service name in Japanese.
    name_jp: Optional[str] = None
    # The shipping service name in simplified Chinese
    name_zh: Optional[str] = None
    # The unique identifier of the shipping service being retrieved.<br><br>This value can be input in the <a href="/develop/api/sell/edelivery_international_shipping_api#sell-edelivery_international_shipping_api-package-createpackage.packageinforequest.shippingserviceid">shippingServiceId</a> field when creating a package through the the <b>createPackage</b> method.
    shipping_service_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ServiceInfoResponses:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ServiceInfoResponses
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ServiceInfoResponses()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .directions_responses import DirectionsResponses
        from .incoterm_enum import IncotermEnum

        from .directions_responses import DirectionsResponses
        from .incoterm_enum import IncotermEnum

        fields: dict[str, Callable[[Any], None]] = {
            "descriptionEn": lambda n : setattr(self, 'description_en', n.get_str_value()),
            "descriptionHk": lambda n : setattr(self, 'description_hk', n.get_str_value()),
            "descriptionJp": lambda n : setattr(self, 'description_jp', n.get_str_value()),
            "descriptionZh": lambda n : setattr(self, 'description_zh', n.get_str_value()),
            "directions": lambda n : setattr(self, 'directions', n.get_collection_of_object_values(DirectionsResponses)),
            "incoterm": lambda n : setattr(self, 'incoterm', n.get_enum_value(IncotermEnum)),
            "maxLength": lambda n : setattr(self, 'max_length', n.get_float_value()),
            "maxTotalLength": lambda n : setattr(self, 'max_total_length', n.get_float_value()),
            "maxWeight": lambda n : setattr(self, 'max_weight', n.get_float_value()),
            "nameEn": lambda n : setattr(self, 'name_en', n.get_str_value()),
            "nameHk": lambda n : setattr(self, 'name_hk', n.get_str_value()),
            "nameJp": lambda n : setattr(self, 'name_jp', n.get_str_value()),
            "nameZh": lambda n : setattr(self, 'name_zh', n.get_str_value()),
            "shippingServiceId": lambda n : setattr(self, 'shipping_service_id', n.get_str_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_str_value("descriptionEn", self.description_en)
        writer.write_str_value("descriptionHk", self.description_hk)
        writer.write_str_value("descriptionJp", self.description_jp)
        writer.write_str_value("descriptionZh", self.description_zh)
        writer.write_collection_of_object_values("directions", self.directions)
        writer.write_enum_value("incoterm", self.incoterm)
        writer.write_float_value("maxLength", self.max_length)
        writer.write_float_value("maxTotalLength", self.max_total_length)
        writer.write_float_value("maxWeight", self.max_weight)
        writer.write_str_value("nameEn", self.name_en)
        writer.write_str_value("nameHk", self.name_hk)
        writer.write_str_value("nameJp", self.name_jp)
        writer.write_str_value("nameZh", self.name_zh)
        writer.write_str_value("shippingServiceId", self.shipping_service_id)
        writer.write_additional_data_value(self.additional_data)
    

