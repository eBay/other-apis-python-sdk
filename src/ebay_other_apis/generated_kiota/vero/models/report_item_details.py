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
    from .country_code_enum import CountryCodeEnum
    from .world_region_enum import WorldRegionEnum

@dataclass
class ReportItemDetails(AdditionalDataHolder, Parsable):
    """
    This type defines the details of an item being reported for violating a product owner's copyright, trademark, or intellectual property rights.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The brand name of the item being reported for VeRO violation.<br><br><b>Max length:</b> 50 characters
    brand: Optional[str] = None
    # If the VeRO Program member wants a copy of the Notice of Claimed Infringement (NOCI) document sent to their email address, this field should be included in the request and set to <code>true</code>. This same document is automatically sent to the seller of the reported item.<br><br>As this field defaults to <code>true</code>, the report will be automatically emailed if this field is omitted.<br><br><b>Default:</b> true
    copy_email_to_rights_owner: Optional[bool] = None
    # If the infringement type stated in the <b>VeroReasonCodeId</b> has anything to do with which country the item is being shipped to, each country that would trigger this infringement type should be specified in this comma-delimited array.<br><br>This field is required when the <b>veroReasonCodeId</b> is <code>9037</code> (Item(s) is unlawful importation of product bearing trademark).
    countries: Optional[list[CountryCodeEnum]] = None
    # This field is used to provide further information about the VeRO reason code.<br><br>This field is required when the <b>veroReasonCodeId</b> is <code>9052</code> or <code>7052</code> (Other - Provide details information in additional information box below).<br><br><b>Max length:</b> 1000 characters
    detailed_message: Optional[str] = None
    # The unique identifier of the listing being reported for the alleged infringement.
    item_id: Optional[str] = None
    # This field is used by the VeRO Program member to provide more details to the seller as to why the item is being reported for the alleged infringement.<br><br><b>Max length:</b> 1000 characters
    message_to_seller: Optional[str] = None
    # This field is used to specify the number of a product patent that is being violated.<br><br>This field is required when the <b>veroReasonCodeId</b> is <code>9048</code> (Item(s) infringes a valid patent).<br><br><b>Max length:</b> 15 characters
    patent: Optional[str] = None
    # If the infringement type stated in the <b>veroReasonCodeId</b> has anything to do with which geographical region the item is being shipped to, each region that would trigger this infringement type should be specified in this comma-delimited array.
    regions: Optional[list[WorldRegionEnum]] = None
    # The unique identifier for the type of claimed infringement.<br><br>Use <a href="/develop/api/sell/vero_public_apis#sell-vero_public_apis-vero_reason_code-getveroreasoncodes">getVeroReasonCodes</a> to retrieve a list of valid reason codes for a given eBay site.
    vero_reason_code_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReportItemDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReportItemDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReportItemDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .country_code_enum import CountryCodeEnum
        from .world_region_enum import WorldRegionEnum

        from .country_code_enum import CountryCodeEnum
        from .world_region_enum import WorldRegionEnum

        fields: dict[str, Callable[[Any], None]] = {
            "brand": lambda n : setattr(self, 'brand', n.get_str_value()),
            "copyEmailToRightsOwner": lambda n : setattr(self, 'copy_email_to_rights_owner', n.get_bool_value()),
            "countries": lambda n : setattr(self, 'countries', n.get_collection_of_enum_values(CountryCodeEnum)),
            "detailedMessage": lambda n : setattr(self, 'detailed_message', n.get_str_value()),
            "itemId": lambda n : setattr(self, 'item_id', n.get_str_value()),
            "messageToSeller": lambda n : setattr(self, 'message_to_seller', n.get_str_value()),
            "patent": lambda n : setattr(self, 'patent', n.get_str_value()),
            "regions": lambda n : setattr(self, 'regions', n.get_collection_of_enum_values(WorldRegionEnum)),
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
        writer.write_str_value("brand", self.brand)
        writer.write_bool_value("copyEmailToRightsOwner", self.copy_email_to_rights_owner)
        writer.write_collection_of_enum_values("countries", self.countries)
        writer.write_str_value("detailedMessage", self.detailed_message)
        writer.write_str_value("itemId", self.item_id)
        writer.write_str_value("messageToSeller", self.message_to_seller)
        writer.write_str_value("patent", self.patent)
        writer.write_collection_of_enum_values("regions", self.regions)
        writer.write_str_value("veroReasonCodeId", self.vero_reason_code_id)
        writer.write_additional_data_value(self.additional_data)
    

