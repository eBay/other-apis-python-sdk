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
    from .contact import Contact
    from .phone import Phone

@dataclass
class BusinessAccount(AdditionalDataHolder, Parsable):
    """
    The type that defines the fields for the business account information.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The business address associated with the user's eBay business account.
    address: Optional[Address] = None
    # An alternate business name or trade name used by the business on eBay.
    doing_business_as: Optional[str] = None
    # The email address associated with the business account on eBay.
    email: Optional[str] = None
    # The official name of the business associated with the eBay user's account.
    name: Optional[str] = None
    # The container that returns the contact details of the person who is the primary contact for this account.
    primary_contact: Optional[Contact] = None
    # The container that returns the primary phone number for the business account.
    primary_phone: Optional[Phone] = None
    # The container that returns the secondary phone number for the business account.
    secondary_phone: Optional[Phone] = None
    # The business website address associated with the eBay account.
    website: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BusinessAccount:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BusinessAccount
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BusinessAccount()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .address import Address
        from .contact import Contact
        from .phone import Phone

        from .address import Address
        from .contact import Contact
        from .phone import Phone

        fields: dict[str, Callable[[Any], None]] = {
            "address": lambda n : setattr(self, 'address', n.get_object_value(Address)),
            "doingBusinessAs": lambda n : setattr(self, 'doing_business_as', n.get_str_value()),
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "primaryContact": lambda n : setattr(self, 'primary_contact', n.get_object_value(Contact)),
            "primaryPhone": lambda n : setattr(self, 'primary_phone', n.get_object_value(Phone)),
            "secondaryPhone": lambda n : setattr(self, 'secondary_phone', n.get_object_value(Phone)),
            "website": lambda n : setattr(self, 'website', n.get_str_value()),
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
        writer.write_object_value("address", self.address)
        writer.write_str_value("doingBusinessAs", self.doing_business_as)
        writer.write_str_value("email", self.email)
        writer.write_str_value("name", self.name)
        writer.write_object_value("primaryContact", self.primary_contact)
        writer.write_object_value("primaryPhone", self.primary_phone)
        writer.write_object_value("secondaryPhone", self.secondary_phone)
        writer.write_str_value("website", self.website)
        writer.write_additional_data_value(self.additional_data)
    

