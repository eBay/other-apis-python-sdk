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
    from .agent_preference_list_response import AgentPreferenceListResponse

@dataclass
class AgentModelResponses(AdditionalDataHolder, Parsable):
    """
    This type defines the fields that describe an EU AR agent.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The address of the EU AR agent.
    agent_address: Optional[str] = None
    # The name of the EU AR agent.
    agent_name: Optional[str] = None
    # The phone number of the EU AR agent.
    agent_phone: Optional[str] = None
    # This array returns the supported shipping countries and eBay user IDs associated with the EU AR agent.
    agent_preferences: Optional[list[AgentPreferenceListResponse]] = None
    # The seller-defined setting name of the AR agent.
    ar_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AgentModelResponses:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AgentModelResponses
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AgentModelResponses()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .agent_preference_list_response import AgentPreferenceListResponse

        from .agent_preference_list_response import AgentPreferenceListResponse

        fields: dict[str, Callable[[Any], None]] = {
            "agentAddress": lambda n : setattr(self, 'agent_address', n.get_str_value()),
            "agentName": lambda n : setattr(self, 'agent_name', n.get_str_value()),
            "agentPhone": lambda n : setattr(self, 'agent_phone', n.get_str_value()),
            "agentPreferences": lambda n : setattr(self, 'agent_preferences', n.get_collection_of_object_values(AgentPreferenceListResponse)),
            "arName": lambda n : setattr(self, 'ar_name', n.get_str_value()),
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
        writer.write_collection_of_object_values("agentPreferences", self.agent_preferences)
        writer.write_str_value("arName", self.ar_name)
        writer.write_additional_data_value(self.additional_data)
    

