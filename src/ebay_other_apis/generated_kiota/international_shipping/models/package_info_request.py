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
    from .agent_info_data import AgentInfoData
    from .incoterm_enum import IncotermEnum
    from .item_request import ItemRequest
    from .ship_to_address_request_data import ShipToAddressRequestData
    from .special_service_detail import SpecialServiceDetail

@dataclass
class PackageInfoRequest(AdditionalDataHolder, Parsable):
    """
    This type is used to specify the package information needed to create a package.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container specifies the EU AR agent information associated with the package.<br><br>This information can be retrieved using the <a href="/develop/api/sell/edelivery_international_shipping_api#sell-edelivery_international_shipping_api-agents-getagents">getAgents</a>  method.
    agent_info_request: Optional[AgentInfoData] = None
    # The unique identifier of the consign address to be associated with the package.<br><br>This ID can be retrieved using the <a href="/develop/api/sell/edelivery_international_shipping_api#sell-edelivery_international_shipping_api-consign_preference-getconsignpreferences">getConsignPreferences</a> method.
    consign_preference_id: Optional[str] = None
    # The incoterm information associated with the package.<br><br><b>Supported values</b>:<ul><li><code>DDP</code></li><li><code>DDU</code></li></ul>
    incoterm: Optional[IncotermEnum] = None
    # This array is used to specify applicable information about the eBay line item(s) that will be included in the package.
    items: Optional[list[ItemRequest]] = None
    # This field is used to limit the maximum number of parcels used in a single order. If the order has more than one parcel, revise this value to increase the limit.
    max_quantity_limit: Optional[int] = None
    # A seller-defined comment about the package.
    package_comment: Optional[str] = None
    # The height of the package in centimeters.
    package_height: Optional[float] = None
    # The length of the package in centimeters.
    package_length: Optional[float] = None
    # The weight of the package in grams.
    package_weight: Optional[float] = None
    # The width of the package in centimeters.
    package_width: Optional[float] = None
    # The unique identifier of the ship-from address used for the package.<br><br>Use the <a href="/develop/api/sell/edelivery_international_shipping_api#sell-edelivery_international_shipping_api-address_preference-getaddresspreferences">getAddressPreferences</a> method to retrieve valid ship-from <b>addressId</b> values associated with your account.
    ship_from_address_id: Optional[str] = None
    # This container specifies the address details of the address ship-to address.
    ship_to_address: Optional[ShipToAddressRequestData] = None
    # The unique identifier of the shipping service being used for the package.<br><br>This value can be retrieved using the <a href="/develop/api/sell/edelivery_international_shipping_api#sell-edelivery_international_shipping_api-services-getservices">getServices</a> method.
    shipping_service_id: Optional[str] = None
    # This container specifies any special service details about the package, such as any insurance fee, required signatures, or delivery exceptions.
    special_service_detail: Optional[SpecialServiceDetail] = None
    # The declared value of a large carriage (a combination of several orders together).
    value_for_carriage: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PackageInfoRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PackageInfoRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PackageInfoRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .agent_info_data import AgentInfoData
        from .incoterm_enum import IncotermEnum
        from .item_request import ItemRequest
        from .ship_to_address_request_data import ShipToAddressRequestData
        from .special_service_detail import SpecialServiceDetail

        from .agent_info_data import AgentInfoData
        from .incoterm_enum import IncotermEnum
        from .item_request import ItemRequest
        from .ship_to_address_request_data import ShipToAddressRequestData
        from .special_service_detail import SpecialServiceDetail

        fields: dict[str, Callable[[Any], None]] = {
            "agentInfoRequest": lambda n : setattr(self, 'agent_info_request', n.get_object_value(AgentInfoData)),
            "consignPreferenceId": lambda n : setattr(self, 'consign_preference_id', n.get_str_value()),
            "incoterm": lambda n : setattr(self, 'incoterm', n.get_enum_value(IncotermEnum)),
            "items": lambda n : setattr(self, 'items', n.get_collection_of_object_values(ItemRequest)),
            "maxQuantityLimit": lambda n : setattr(self, 'max_quantity_limit', n.get_int_value()),
            "packageComment": lambda n : setattr(self, 'package_comment', n.get_str_value()),
            "packageHeight": lambda n : setattr(self, 'package_height', n.get_float_value()),
            "packageLength": lambda n : setattr(self, 'package_length', n.get_float_value()),
            "packageWeight": lambda n : setattr(self, 'package_weight', n.get_float_value()),
            "packageWidth": lambda n : setattr(self, 'package_width', n.get_float_value()),
            "shipFromAddressId": lambda n : setattr(self, 'ship_from_address_id', n.get_str_value()),
            "shipToAddress": lambda n : setattr(self, 'ship_to_address', n.get_object_value(ShipToAddressRequestData)),
            "shippingServiceId": lambda n : setattr(self, 'shipping_service_id', n.get_str_value()),
            "specialServiceDetail": lambda n : setattr(self, 'special_service_detail', n.get_object_value(SpecialServiceDetail)),
            "valueForCarriage": lambda n : setattr(self, 'value_for_carriage', n.get_str_value()),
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
        writer.write_object_value("agentInfoRequest", self.agent_info_request)
        writer.write_str_value("consignPreferenceId", self.consign_preference_id)
        writer.write_enum_value("incoterm", self.incoterm)
        writer.write_collection_of_object_values("items", self.items)
        writer.write_int_value("maxQuantityLimit", self.max_quantity_limit)
        writer.write_str_value("packageComment", self.package_comment)
        writer.write_float_value("packageHeight", self.package_height)
        writer.write_float_value("packageLength", self.package_length)
        writer.write_float_value("packageWeight", self.package_weight)
        writer.write_float_value("packageWidth", self.package_width)
        writer.write_str_value("shipFromAddressId", self.ship_from_address_id)
        writer.write_object_value("shipToAddress", self.ship_to_address)
        writer.write_str_value("shippingServiceId", self.shipping_service_id)
        writer.write_object_value("specialServiceDetail", self.special_service_detail)
        writer.write_str_value("valueForCarriage", self.value_for_carriage)
        writer.write_additional_data_value(self.additional_data)
    

