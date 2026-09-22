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
    from .address import Address
    from .phone import Phone

@dataclass
class IndividualAccount(AdditionalDataHolder, Parsable):
    """
    The type that defines the fields for information about an individual eBay account.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The eBay user's registration email address.
    email: Optional[str] = None
    # The eBay user's first name.
    first_name: Optional[str] = None
    # The eBay user's last name.
    last_name: Optional[str] = None
    # The primary phone number associated with the individual account, if available.
    primary_phone: Optional[Phone] = None
    # The container that returns the eBay user's address information.
    registration_address: Optional[Address] = None
    # A secondary phone number registered with the individual eBay account.
    secondary_phone: Optional[Phone] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> IndividualAccount:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: IndividualAccount
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return IndividualAccount()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .address import Address
        from .phone import Phone

        from .address import Address
        from .phone import Phone

        fields: dict[str, Callable[[Any], None]] = {
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
            "firstName": lambda n : setattr(self, 'first_name', n.get_str_value()),
            "lastName": lambda n : setattr(self, 'last_name', n.get_str_value()),
            "primaryPhone": lambda n : setattr(self, 'primary_phone', n.get_object_value(Phone)),
            "registrationAddress": lambda n : setattr(self, 'registration_address', n.get_object_value(Address)),
            "secondaryPhone": lambda n : setattr(self, 'secondary_phone', n.get_object_value(Phone)),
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
        writer.write_str_value("email", self.email)
        writer.write_str_value("firstName", self.first_name)
        writer.write_str_value("lastName", self.last_name)
        writer.write_object_value("primaryPhone", self.primary_phone)
        writer.write_object_value("registrationAddress", self.registration_address)
        writer.write_object_value("secondaryPhone", self.secondary_phone)
        writer.write_additional_data_value(self.additional_data)
    

