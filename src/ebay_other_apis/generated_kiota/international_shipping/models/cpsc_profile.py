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
    from .cpsc_type_enum import CpscTypeEnum

@dataclass
class CpscProfile(AdditionalDataHolder, Parsable):
    """
    This type defines the fields that provide information about a CPSC profile.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the CPSC profile assigned by eDIS.<br><br>This ID can be used to associate a SKU with this CPSC profile when creating a package.
    cpsc_profile_id: Optional[str] = None
    # The name of the CPSC profile.
    name: Optional[str] = None
    # This enum returns the type of the CPSC profile.<br><br><b>Valid values:</b><ul><li><code>REF_PGA</code></li><li><code>FULL_PGA</code></li></ul>
    type: Optional[CpscTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CpscProfile:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CpscProfile
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CpscProfile()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .cpsc_type_enum import CpscTypeEnum

        from .cpsc_type_enum import CpscTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "cpscProfileId": lambda n : setattr(self, 'cpsc_profile_id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(CpscTypeEnum)),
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
        writer.write_str_value("cpscProfileId", self.cpsc_profile_id)
        writer.write_str_value("name", self.name)
        writer.write_enum_value("type", self.type)
        writer.write_additional_data_value(self.additional_data)
    

