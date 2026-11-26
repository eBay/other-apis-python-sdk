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
    from .consign_type_enum import ConsignTypeEnum
    from .pickup_address_request_data import PickupAddressRequestData
    from .pick_up_time_type_enum import PickUpTimeTypeEnum

@dataclass
class CreateConsignPreferenceRequestData(AdditionalDataHolder, Parsable):
    """
    This type is used to specify the address details used to create a consign address.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The name of the consign address.
    consign_preference_name: Optional[str] = None
    # The unique identifier of a drop-off site location. This value can be retrieved using the <a href="/develop/api/sell/edelivery_international_shipping_api#sell-edelivery_international_shipping_api-dropoff_sites-getdropoffsites">getDropoffSites</a> method.<br><br>This field is required if the <code>DROPOFF</code> address type is specified.
    dropoff_site_id: Optional[str] = None
    # This container is used to specify the address details used to create a pickup-from address.<br><br>This container is required if the <code>PICK_UP</code> address type is specified.
    pickup_address: Optional[PickupAddressRequestData] = None
    # The pickup time that the pickup location supports.<br><br>This field is required if the <code>PICK_UP</code> address type is specified.
    pickup_time: Optional[PickUpTimeTypeEnum] = None
    # The address type of the consign address.<br><br><b>Valid values</b>:<ul><li><code>PICK_UP</code></li><li><code>DROP_OFF</code></li><li><code>FORWARD_DEPLOYMENT</code></li><li><code>RDC</code></li><li><code>RDC_DROP_OFF</code></li><li><code>CN_POST_DROP_OFF</code></li><li><code>CN_POST_PICK_UP</code></li><li><code>HK_POST_DROP_OFF</code></li></ul>
    type: Optional[ConsignTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateConsignPreferenceRequestData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateConsignPreferenceRequestData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateConsignPreferenceRequestData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .consign_type_enum import ConsignTypeEnum
        from .pickup_address_request_data import PickupAddressRequestData
        from .pick_up_time_type_enum import PickUpTimeTypeEnum

        from .consign_type_enum import ConsignTypeEnum
        from .pickup_address_request_data import PickupAddressRequestData
        from .pick_up_time_type_enum import PickUpTimeTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "consignPreferenceName": lambda n : setattr(self, 'consign_preference_name', n.get_str_value()),
            "dropoffSiteId": lambda n : setattr(self, 'dropoff_site_id', n.get_str_value()),
            "pickupAddress": lambda n : setattr(self, 'pickup_address', n.get_object_value(PickupAddressRequestData)),
            "pickupTime": lambda n : setattr(self, 'pickup_time', n.get_enum_value(PickUpTimeTypeEnum)),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(ConsignTypeEnum)),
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
        writer.write_str_value("consignPreferenceName", self.consign_preference_name)
        writer.write_str_value("dropoffSiteId", self.dropoff_site_id)
        writer.write_object_value("pickupAddress", self.pickup_address)
        writer.write_enum_value("pickupTime", self.pickup_time)
        writer.write_enum_value("type", self.type)
        writer.write_additional_data_value(self.additional_data)
    

