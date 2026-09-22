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
class ReportViolationDetails(AdditionalDataHolder, Parsable):
    """
    This type defines the details of the item, live event, or shoppable video being reported for violating a product owner's copyright, trademark, or intellectual property rights.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The brand name of the item being reported for VeRO violation.<br><br><b>Max length:</b> 50 characters
    brand: Optional[str] = None
    # This array specifies a list of links to the location of the copyrighted work(s) you claim is being infringed upon. Each link must be specific to where the original work is located, as a link to a general webpage will not suffice.<br><br>Up to <b>20</b> entries may be supplied.<br><br><b>Max length per entry:</b> 1500 characters
    copyrights: Optional[list[str]] = None
    # If the infringement type stated in the <b>VeroReasonCodeId</b> has anything to do with which country the item is being shipped to, each country that would trigger this infringement type should be specified in this comma-delimited array.<br><br>This field is required when the <b>veroReasonCodeId</b> is <code>2861</code> (Item(s) is unlawful importation of product bearing trademark).
    countries: Optional[list[CountryCodeEnum]] = None
    # <span class="tablenote"><b>Note:</b> Not currently available. This field is reserved for a future release when <code>LIVE_EVENT</code> reporting is supported.</span><br>The eBay live event identifier for the reported infringement.<br><br>This field is required when <b>reportType</b> is <code>LIVE_EVENT</code>. This field is not applicable when <b>reportType</b> is <code>LISTING</code> or <code>SHOPPABLE_VIDEO</code>.
    event_id: Optional[str] = None
    # A description detailing how and where the rights owner's IP is being infringed upon.<br><br><b>Max length:</b> 1000 characters
    evidence_of_ip: Optional[str] = None
    # The description of why you believe the item or listing infringes your rights.<br><br><b>Max length:</b> 1000 characters
    infringement_description: Optional[str] = None
    # The unique identifier of the listing being reported for the alleged infringement.
    item_id: Optional[str] = None
    # This boolean indicates whether the infringement appears in the item description or not.
    listing_description_has_violation: Optional[bool] = None
    # This field is used by the VeRO Program member to provide more details to the seller as to why the item is being reported for the alleged infringement.<br><br><b>Max length:</b> 1000 characters
    message_to_seller: Optional[str] = None
    # If the infringement type stated in the <b>veroReasonCodeId</b> has anything to do with which geographical region the item is being shipped to, each region that would trigger this infringement type should be specified in this comma-delimited array. <br><br>This field is required when the <b>veroReasonCodeId</b> is <code>2861</code>.
    regions: Optional[list[WorldRegionEnum]] = None
    # This field can be used to provide registration information if the applicable intellectual property right is registered (for example: registration number, IP office name, or link to registration).<br><br>This field is required when <b>veroReasonCodeId</b> is <code>9031</code>, <code>9036</code>, <code>9048</code>, or <code>9049</code>.<br><br><b>Max length:</b> 1000 characters
    registration_number: Optional[str] = None
    # This array is used to specify a list of URLs for images in the listing that you claim infringe your copyrighted work(s). You may right-click an image in the eBay listing and copy the image URL, or describe the infringing content in the listing.<br><br>Up to <b>20</b> image URLs may be supplied at any time.<br><br><b>Max length per URL:</b> 1500 characters
    reported_image_urls: Optional[list[str]] = None
    # The time stamp indicating where the infringing content appears in the live event or shoppable video (for example, ISO-8601).<br><br>This field is required when <b>reportType</b> is <code>LIVE_EVENT</code> or <code>SHOPPABLE_VIDEO</code>.
    timestamp: Optional[str] = None
    # The unique identifier for the type of claimed infringement.<br><br>Use <a href="/develop/api/sell/vero_api_v2#sell-vero_api_v2-vero_reason_code-getveroreasoncodes" >getVeroReasonCodes</a> to retrieve a list of valid reason codes for a given eBay site.
    vero_reason_code_id: Optional[str] = None
    # <span class="tablenote"><b>Note:</b> Not currently available. This field is reserved for a future release when <code>SHOPPABLE_VIDEO</code> reporting is supported.</span><br>The shoppable video identifier for the reported infringement.<br><br>This field is required when <b>reportType</b> is <code>SHOPPABLE_VIDEO</code>. This field is not applicable when <b>reportType</b> is <code>LISTING</code> or <code>LIVE_EVENT</code>.
    video_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReportViolationDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReportViolationDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReportViolationDetails()
    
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
            "copyrights": lambda n : setattr(self, 'copyrights', n.get_collection_of_primitive_values(str)),
            "countries": lambda n : setattr(self, 'countries', n.get_collection_of_enum_values(CountryCodeEnum)),
            "eventId": lambda n : setattr(self, 'event_id', n.get_str_value()),
            "evidenceOfIp": lambda n : setattr(self, 'evidence_of_ip', n.get_str_value()),
            "infringementDescription": lambda n : setattr(self, 'infringement_description', n.get_str_value()),
            "itemId": lambda n : setattr(self, 'item_id', n.get_str_value()),
            "listingDescriptionHasViolation": lambda n : setattr(self, 'listing_description_has_violation', n.get_bool_value()),
            "messageToSeller": lambda n : setattr(self, 'message_to_seller', n.get_str_value()),
            "regions": lambda n : setattr(self, 'regions', n.get_collection_of_enum_values(WorldRegionEnum)),
            "registrationNumber": lambda n : setattr(self, 'registration_number', n.get_str_value()),
            "reportedImageUrls": lambda n : setattr(self, 'reported_image_urls', n.get_collection_of_primitive_values(str)),
            "timestamp": lambda n : setattr(self, 'timestamp', n.get_str_value()),
            "veroReasonCodeId": lambda n : setattr(self, 'vero_reason_code_id', n.get_str_value()),
            "videoId": lambda n : setattr(self, 'video_id', n.get_str_value()),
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
        writer.write_collection_of_primitive_values("copyrights", self.copyrights)
        writer.write_collection_of_enum_values("countries", self.countries)
        writer.write_str_value("eventId", self.event_id)
        writer.write_str_value("evidenceOfIp", self.evidence_of_ip)
        writer.write_str_value("infringementDescription", self.infringement_description)
        writer.write_str_value("itemId", self.item_id)
        writer.write_bool_value("listingDescriptionHasViolation", self.listing_description_has_violation)
        writer.write_str_value("messageToSeller", self.message_to_seller)
        writer.write_collection_of_enum_values("regions", self.regions)
        writer.write_str_value("registrationNumber", self.registration_number)
        writer.write_collection_of_primitive_values("reportedImageUrls", self.reported_image_urls)
        writer.write_str_value("timestamp", self.timestamp)
        writer.write_str_value("veroReasonCodeId", self.vero_reason_code_id)
        writer.write_str_value("videoId", self.video_id)
        writer.write_additional_data_value(self.additional_data)
    

