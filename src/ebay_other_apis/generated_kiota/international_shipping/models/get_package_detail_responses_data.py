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
    from .amount import Amount
    from .incoterm_enum import IncotermEnum
    from .item_responses import ItemResponses
    from .package_status_enum import PackageStatusEnum
    from .ship_to_address_responses_data import ShipToAddressResponsesData
    from .special_service_detail import SpecialServiceDetail

@dataclass
class GetPackageDetailResponsesData(AdditionalDataHolder, Parsable):
    """
    This type specifies the details returned for the specified package.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container returns EU AR agent information associated with the package.
    agent_info_response: Optional[AgentInfoData] = None
    # The unique identifier of the consign address associated with the package.
    consign_preference_id: Optional[str] = None
    # The incoterm information associated with the package.<br><br><b>Supported values</b>:<ul><li><code>DDP</code></li><li><code>DDU</code></li></ul>
    incoterm: Optional[IncotermEnum] = None
    # This array returns information about the eBay line item(s) that are included in the package.
    items: Optional[list[ItemResponses]] = None
    # The last-mile tracking number of the package.<br><br>This field is only returned if the last-mile tracking number is provided by the carrier.
    last_mile_tracking_number: Optional[str] = None
    # The seller-defined remark to the buyer associated with the package.
    package_comment: Optional[str] = None
    # The height of the package in centimeters.
    package_height: Optional[float] = None
    # The unique identifier of the package.
    package_id: Optional[str] = None
    # The length of the package in centimeters.
    package_length: Optional[float] = None
    # The current status of the package.
    package_status: Optional[PackageStatusEnum] = None
    # The weight of the package in grams.
    package_weight: Optional[float] = None
    # The width of the package in centimeters.
    package_width: Optional[float] = None
    # The actual payment cost of the package.
    payment_cost: Optional[Amount] = None
    # The unique identifier of the ship-from address associated with the package.
    ship_from_address_id: Optional[str] = None
    # This container returns information about the address the package is being shipped to.
    ship_to_address: Optional[ShipToAddressResponsesData] = None
    # The unique identifier of the shipping service used for the package.
    shipping_service_id: Optional[str] = None
    # This container returns any special services associated with this package.<br><br><span class="tablenote"><b>Note:</b> This field is always returned, but will show as null or have an empty value if not defined/applicable.</span>
    special_service_detail: Optional[SpecialServiceDetail] = None
    # The declared value of the package.
    value_for_carriage: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetPackageDetailResponsesData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetPackageDetailResponsesData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetPackageDetailResponsesData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .agent_info_data import AgentInfoData
        from .amount import Amount
        from .incoterm_enum import IncotermEnum
        from .item_responses import ItemResponses
        from .package_status_enum import PackageStatusEnum
        from .ship_to_address_responses_data import ShipToAddressResponsesData
        from .special_service_detail import SpecialServiceDetail

        from .agent_info_data import AgentInfoData
        from .amount import Amount
        from .incoterm_enum import IncotermEnum
        from .item_responses import ItemResponses
        from .package_status_enum import PackageStatusEnum
        from .ship_to_address_responses_data import ShipToAddressResponsesData
        from .special_service_detail import SpecialServiceDetail

        fields: dict[str, Callable[[Any], None]] = {
            "agentInfoResponse": lambda n : setattr(self, 'agent_info_response', n.get_object_value(AgentInfoData)),
            "consignPreferenceId": lambda n : setattr(self, 'consign_preference_id', n.get_str_value()),
            "incoterm": lambda n : setattr(self, 'incoterm', n.get_enum_value(IncotermEnum)),
            "items": lambda n : setattr(self, 'items', n.get_collection_of_object_values(ItemResponses)),
            "lastMileTrackingNumber": lambda n : setattr(self, 'last_mile_tracking_number', n.get_str_value()),
            "packageComment": lambda n : setattr(self, 'package_comment', n.get_str_value()),
            "packageHeight": lambda n : setattr(self, 'package_height', n.get_float_value()),
            "packageId": lambda n : setattr(self, 'package_id', n.get_str_value()),
            "packageLength": lambda n : setattr(self, 'package_length', n.get_float_value()),
            "packageStatus": lambda n : setattr(self, 'package_status', n.get_enum_value(PackageStatusEnum)),
            "packageWeight": lambda n : setattr(self, 'package_weight', n.get_float_value()),
            "packageWidth": lambda n : setattr(self, 'package_width', n.get_float_value()),
            "paymentCost": lambda n : setattr(self, 'payment_cost', n.get_object_value(Amount)),
            "shipFromAddressId": lambda n : setattr(self, 'ship_from_address_id', n.get_str_value()),
            "shipToAddress": lambda n : setattr(self, 'ship_to_address', n.get_object_value(ShipToAddressResponsesData)),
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
        writer.write_object_value("agentInfoResponse", self.agent_info_response)
        writer.write_str_value("consignPreferenceId", self.consign_preference_id)
        writer.write_enum_value("incoterm", self.incoterm)
        writer.write_collection_of_object_values("items", self.items)
        writer.write_str_value("lastMileTrackingNumber", self.last_mile_tracking_number)
        writer.write_str_value("packageComment", self.package_comment)
        writer.write_float_value("packageHeight", self.package_height)
        writer.write_str_value("packageId", self.package_id)
        writer.write_float_value("packageLength", self.package_length)
        writer.write_enum_value("packageStatus", self.package_status)
        writer.write_float_value("packageWeight", self.package_weight)
        writer.write_float_value("packageWidth", self.package_width)
        writer.write_object_value("paymentCost", self.payment_cost)
        writer.write_str_value("shipFromAddressId", self.ship_from_address_id)
        writer.write_object_value("shipToAddress", self.ship_to_address)
        writer.write_str_value("shippingServiceId", self.shipping_service_id)
        writer.write_object_value("specialServiceDetail", self.special_service_detail)
        writer.write_str_value("valueForCarriage", self.value_for_carriage)
        writer.write_additional_data_value(self.additional_data)
    

