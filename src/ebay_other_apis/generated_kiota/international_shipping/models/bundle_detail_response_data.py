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

@dataclass
class BundleDetailResponseData(AdditionalDataHolder, Parsable):
    """
    This type is used to specify information, such as the tracking numbers and consign preference ID, of a bundle.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the consign address associated with the retrieved bundle.
    consign_preference_id: Optional[str] = None
    # This array specifies the tracking numbers of the packages included in the bundle.
    tracking_numbers: Optional[list[str]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BundleDetailResponseData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BundleDetailResponseData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BundleDetailResponseData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "consignPreferenceId": lambda n : setattr(self, 'consign_preference_id', n.get_str_value()),
            "trackingNumbers": lambda n : setattr(self, 'tracking_numbers', n.get_collection_of_primitive_values(str)),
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
        writer.write_str_value("consignPreferenceId", self.consign_preference_id)
        writer.write_collection_of_primitive_values("trackingNumbers", self.tracking_numbers)
        writer.write_additional_data_value(self.additional_data)
    

