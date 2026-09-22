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
    from .get_address_preference_list_responses_data import GetAddressPreferenceListResponsesData

@dataclass
class GetAddressPreferenceListResponses(AdditionalDataHolder, Parsable):
    """
    This type defines the response container associated with the <b>getAddressPreferences</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container returns all ship-from and/or return addresses associated with a seller's eDIS account.
    address_preference_list: Optional[GetAddressPreferenceListResponsesData] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetAddressPreferenceListResponses:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetAddressPreferenceListResponses
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetAddressPreferenceListResponses()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_address_preference_list_responses_data import GetAddressPreferenceListResponsesData

        from .get_address_preference_list_responses_data import GetAddressPreferenceListResponsesData

        fields: dict[str, Callable[[Any], None]] = {
            "addressPreferenceList": lambda n : setattr(self, 'address_preference_list', n.get_object_value(GetAddressPreferenceListResponsesData)),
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
        writer.write_object_value("addressPreferenceList", self.address_preference_list)
        writer.write_additional_data_value(self.additional_data)
    

