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
class PickupAddressResponsesData(AdditionalDataHolder, Parsable):
    """
    This type defines the fields used to specify location and contact information for a pickup-from consign address associated with a seller's eDIS account.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The city code of the pickup address.<br><br>See <a href="https://www.edisebay.com/open/development-guide-detail?id=36" target="_blank">eDIS Address Code Reference Data</a> for valid city codes.
    city: Optional[str] = None
    # The city name of the pickup address.
    city_name: Optional[str] = None
    # The name of the company associated with the pickup address.
    company: Optional[str] = None
    # The name of the contact person associated with the pickup address.
    contact: Optional[str] = None
    # The two-letter country code of the pickup address.
    country_code: Optional[str] = None
    # The name of the country of the pickup address.
    country_name: Optional[str] = None
    # The district code of the pickup address.<br><br>See <a href="https://www.edisebay.com/open/development-guide-detail?id=36" target="_blank">eDIS Address Code Reference Data</a> for valid district codes.
    district: Optional[str] = None
    # The district name of the pickup address.
    district_name: Optional[str] = None
    # The name of the pickup address.
    name: Optional[str] = None
    # The phone number associated with the pickup address.
    phone: Optional[str] = None
    # The postal code of the pickup address.
    postcode: Optional[str] = None
    # The province code of the pickup address.<br><br>See <a href="https://www.edisebay.com/open/development-guide-detail?id=36" target="_blank">eDIS Address Code Reference Data</a> for valid province codes.
    province: Optional[str] = None
    # The name of the province of the pickup address.
    province_name: Optional[str] = None
    # The first line of the street address of the pickup address.
    street1: Optional[str] = None
    # The second line, if applicable, of the street address of the pickup address.
    street2: Optional[str] = None
    # The third line, if applicable, of the street address of the pickup address.
    street3: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PickupAddressResponsesData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PickupAddressResponsesData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PickupAddressResponsesData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "city": lambda n : setattr(self, 'city', n.get_str_value()),
            "cityName": lambda n : setattr(self, 'city_name', n.get_str_value()),
            "company": lambda n : setattr(self, 'company', n.get_str_value()),
            "contact": lambda n : setattr(self, 'contact', n.get_str_value()),
            "countryCode": lambda n : setattr(self, 'country_code', n.get_str_value()),
            "countryName": lambda n : setattr(self, 'country_name', n.get_str_value()),
            "district": lambda n : setattr(self, 'district', n.get_str_value()),
            "districtName": lambda n : setattr(self, 'district_name', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "phone": lambda n : setattr(self, 'phone', n.get_str_value()),
            "postcode": lambda n : setattr(self, 'postcode', n.get_str_value()),
            "province": lambda n : setattr(self, 'province', n.get_str_value()),
            "provinceName": lambda n : setattr(self, 'province_name', n.get_str_value()),
            "street1": lambda n : setattr(self, 'street1', n.get_str_value()),
            "street2": lambda n : setattr(self, 'street2', n.get_str_value()),
            "street3": lambda n : setattr(self, 'street3', n.get_str_value()),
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
        writer.write_str_value("city", self.city)
        writer.write_str_value("cityName", self.city_name)
        writer.write_str_value("company", self.company)
        writer.write_str_value("contact", self.contact)
        writer.write_str_value("countryCode", self.country_code)
        writer.write_str_value("countryName", self.country_name)
        writer.write_str_value("district", self.district)
        writer.write_str_value("districtName", self.district_name)
        writer.write_str_value("name", self.name)
        writer.write_str_value("phone", self.phone)
        writer.write_str_value("postcode", self.postcode)
        writer.write_str_value("province", self.province)
        writer.write_str_value("provinceName", self.province_name)
        writer.write_str_value("street1", self.street1)
        writer.write_str_value("street2", self.street2)
        writer.write_str_value("street3", self.street3)
        writer.write_additional_data_value(self.additional_data)
    

