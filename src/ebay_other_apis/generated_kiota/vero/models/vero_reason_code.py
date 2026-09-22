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
    from .reason_code_detail_type import ReasonCodeDetailType

@dataclass
class VeroReasonCode(AdditionalDataHolder, Parsable):
    """
    This type is used to define the details of a VeRO reason code for a specific site.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The eBay site for which reason code details are returned.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # This container includes both brief and detailed text descriptions for the VeRO program intellectual property right infringement reason, as well as the ID for the reason code.
    reason_code_details: Optional[list[ReasonCodeDetailType]] = None
    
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
        from .reason_code_detail_type import ReasonCodeDetailType

        from .marketplace_id_enum import MarketplaceIdEnum
        from .reason_code_detail_type import ReasonCodeDetailType

        fields: dict[str, Callable[[Any], None]] = {
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "reasonCodeDetails": lambda n : setattr(self, 'reason_code_details', n.get_collection_of_object_values(ReasonCodeDetailType)),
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
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_collection_of_object_values("reasonCodeDetails", self.reason_code_details)
        writer.write_additional_data_value(self.additional_data)
    

