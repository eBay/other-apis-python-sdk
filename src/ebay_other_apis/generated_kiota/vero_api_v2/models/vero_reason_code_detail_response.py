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
    from .vero_reason_code import VeroReasonCode

@dataclass
class VeroReasonCodeDetailResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the response fields returned in the <b>getVeroReasonCodes</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array provides a list of VeRO reason codes, including the ID, marketplace, and brief and detailed descriptions of each code, based on the input criteria.<br><br>If a <b>X-EBAY-C-MARKETPLACE-ID</b> header is used, only VeRO reason codes for that specific site will be returned. If this header is not included, all reason codes for all sites are returned.
    vero_reason_codes: Optional[list[VeroReasonCode]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> VeroReasonCodeDetailResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: VeroReasonCodeDetailResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return VeroReasonCodeDetailResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .vero_reason_code import VeroReasonCode

        from .vero_reason_code import VeroReasonCode

        fields: dict[str, Callable[[Any], None]] = {
            "veroReasonCodes": lambda n : setattr(self, 'vero_reason_codes', n.get_collection_of_object_values(VeroReasonCode)),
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
        writer.write_collection_of_object_values("veroReasonCodes", self.vero_reason_codes)
        writer.write_additional_data_value(self.additional_data)
    

