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
    from .get_battery_qual_list_responses_data import GetBatteryQualListResponsesData

@dataclass
class GetBatteryQualListResponses(AdditionalDataHolder, Parsable):
    """
    This type defines the response container of the <b>getbatteryQualifications</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container returns a list of all battery qualifications associated with an eDIS account.
    battery_qualification_list: Optional[GetBatteryQualListResponsesData] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetBatteryQualListResponses:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetBatteryQualListResponses
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetBatteryQualListResponses()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_battery_qual_list_responses_data import GetBatteryQualListResponsesData

        from .get_battery_qual_list_responses_data import GetBatteryQualListResponsesData

        fields: dict[str, Callable[[Any], None]] = {
            "batteryQualificationList": lambda n : setattr(self, 'battery_qualification_list', n.get_object_value(GetBatteryQualListResponsesData)),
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
        writer.write_object_value("batteryQualificationList", self.battery_qualification_list)
        writer.write_additional_data_value(self.additional_data)
    

