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
class SpecialServiceDetail(AdditionalDataHolder, Parsable):
    """
    This type defines the special service details available for a package.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The insurance fee, if applicable, on the package.<br><br>The insurance amount and currency are consistent with the currency of the destination country
    insurance_fee: Optional[str] = None
    # The package type.<br><br><b>Valid values</b>:<ul><li><code>PAK</code> (limited weight <= 2.5KG)</li><li><code>PACKAGE</code> (limited weight 68KG)</li></ul>
    packaging_type: Optional[str] = None
    # The signature type, if applicable, for the package.<br><br><b>Valid values</b>:<ul><li><code>ISR</code> (Indirect Signature Required)</li><li><code>DSR</code> (Direct Signature Required)</li><li><code>ASR</code> (Adult Signature Required)</li></ul>
    signature_type: Optional[str] = None
    # Any special service types supported for the package.<br><br> For example, <code>SATURDAY_DELIVERY</code> indicates that the item is eligible for Saturday delivery.
    special_service_types: Optional[list[str]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SpecialServiceDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SpecialServiceDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SpecialServiceDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "insuranceFee": lambda n : setattr(self, 'insurance_fee', n.get_str_value()),
            "packagingType": lambda n : setattr(self, 'packaging_type', n.get_str_value()),
            "signatureType": lambda n : setattr(self, 'signature_type', n.get_str_value()),
            "specialServiceTypes": lambda n : setattr(self, 'special_service_types', n.get_collection_of_primitive_values(str)),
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
        writer.write_str_value("insuranceFee", self.insurance_fee)
        writer.write_str_value("packagingType", self.packaging_type)
        writer.write_str_value("signatureType", self.signature_type)
        writer.write_collection_of_primitive_values("specialServiceTypes", self.special_service_types)
        writer.write_additional_data_value(self.additional_data)
    

