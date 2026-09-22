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
    from .marketplace_id_enum import MarketplaceIdEnum

@dataclass
class VeroReasonCode(AdditionalDataHolder, Parsable):
    """
    This type defines the details of a VeRO reason code, including its identifier, the associated marketplace, and the brief and detailed descriptions of the intellectual property right infringement.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The short description of the infringement associated with the reason code.
    brief_text: Optional[str] = None
    # The long description of the infringement associated with the reason code.
    detailed_text: Optional[str] = None
    # The eBay site for which reason code details are returned.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # The unique identifier of a VeRO reason code.
    vero_reason_code_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> VeroReasonCode:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: VeroReasonCode
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return VeroReasonCode()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .marketplace_id_enum import MarketplaceIdEnum

        from .marketplace_id_enum import MarketplaceIdEnum

        fields: dict[str, Callable[[Any], None]] = {
            "briefText": lambda n : setattr(self, 'brief_text', n.get_str_value()),
            "detailedText": lambda n : setattr(self, 'detailed_text', n.get_str_value()),
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "veroReasonCodeId": lambda n : setattr(self, 'vero_reason_code_id', n.get_str_value()),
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
        writer.write_str_value("briefText", self.brief_text)
        writer.write_str_value("detailedText", self.detailed_text)
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_str_value("veroReasonCodeId", self.vero_reason_code_id)
        writer.write_additional_data_value(self.additional_data)
    

