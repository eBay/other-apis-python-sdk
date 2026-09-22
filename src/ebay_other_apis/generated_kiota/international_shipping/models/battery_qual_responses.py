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
    from .li_battery_type_enum import LiBatteryTypeEnum

@dataclass
class BatteryQualResponses(AdditionalDataHolder, Parsable):
    """
    This type defines the fields to describe a battery's qualifications.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The type of the battery.
    battery_type: Optional[LiBatteryTypeEnum] = None
    # The unique identifier of the battery's electric qualification, which indicates that the battery has a certificate of approval for global shipping.
    elec_qualification_id: Optional[str] = None
    # The name of the battery's electric qualification.
    elec_qualification_name: Optional[str] = None
    # The expiration date of the battery qualification.
    expire_date: Optional[str] = None
    # A remark to the seller themselves.<br><br><span class="tablenote"><b>Note:</b> This field is always returned, but will show as null or have an empty value if not defined/applicable.</span>
    remark: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BatteryQualResponses:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BatteryQualResponses
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BatteryQualResponses()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .li_battery_type_enum import LiBatteryTypeEnum

        from .li_battery_type_enum import LiBatteryTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "batteryType": lambda n : setattr(self, 'battery_type', n.get_enum_value(LiBatteryTypeEnum)),
            "elecQualificationId": lambda n : setattr(self, 'elec_qualification_id', n.get_str_value()),
            "elecQualificationName": lambda n : setattr(self, 'elec_qualification_name', n.get_str_value()),
            "expireDate": lambda n : setattr(self, 'expire_date', n.get_str_value()),
            "remark": lambda n : setattr(self, 'remark', n.get_str_value()),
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
        writer.write_enum_value("batteryType", self.battery_type)
        writer.write_str_value("elecQualificationId", self.elec_qualification_id)
        writer.write_str_value("elecQualificationName", self.elec_qualification_name)
        writer.write_str_value("expireDate", self.expire_date)
        writer.write_str_value("remark", self.remark)
        writer.write_additional_data_value(self.additional_data)
    

