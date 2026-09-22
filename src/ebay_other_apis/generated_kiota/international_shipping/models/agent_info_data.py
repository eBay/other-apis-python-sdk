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
class AgentInfoData(AdditionalDataHolder, Parsable):
    """
    This type defines information about an EU AR agent, such as their address, name, and phone number.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The address of the EU AR agent.
    agent_address: Optional[str] = None
    # The name of the EU AR agent.
    agent_name: Optional[str] = None
    # The phone number of the EU AR agent.
    agent_phone: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AgentInfoData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AgentInfoData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AgentInfoData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "agentAddress": lambda n : setattr(self, 'agent_address', n.get_str_value()),
            "agentName": lambda n : setattr(self, 'agent_name', n.get_str_value()),
            "agentPhone": lambda n : setattr(self, 'agent_phone', n.get_str_value()),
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
        writer.write_str_value("agentAddress", self.agent_address)
        writer.write_str_value("agentName", self.agent_name)
        writer.write_str_value("agentPhone", self.agent_phone)
        writer.write_additional_data_value(self.additional_data)
    

