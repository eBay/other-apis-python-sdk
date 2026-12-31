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
class GetTrackingDetailResponsesData(AdditionalDataHolder, Parsable):
    """
    This type specifies the tracking event details for the specified tracking number.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The city code in which the tracking event occurred.<br><br>See <a href="https://www.edisebay.com/open/development-guide-detail?id=36" target="_blank">eDIS Address Code Reference Data</a> for valid city codes.<br><br><span class="tablenote"><b>Note:</b> This field is always returned, but will show as null or have an empty value if not defined/applicable.</span>
    city: Optional[str] = None
    # The two-letter ISO 3166 country code where the tracking event occurred.
    country: Optional[str] = None
    # The English description of the tracking event.
    description_en: Optional[str] = None
    # The Chinese description of the tracking event.
    description_zh: Optional[str] = None
    # The district code where the tracking event occurred.<br><br>See <a href="https://www.edisebay.com/open/development-guide-detail?id=36" target="_blank">eDIS Address Code Reference Data</a> for valid district codes.<br><br><span class="tablenote"><b>Note:</b> This field is always returned, but will show as null or have an empty value if not defined/applicable.</span>
    district: Optional[str] = None
    # The postal code of where the tracking event occurred.<br><br><span class="tablenote"><b>Note:</b> This field is always returned, but will show as null or have an empty value if not defined/applicable.</span>
    event_postal_code: Optional[str] = None
    # This timestamp indicates the time and date the tracking event occurred.
    event_time: Optional[str] = None
    # The province code where the tracking event occurred.<br><br>See <a href="https://www.edisebay.com/open/development-guide-detail?id=36" target="_blank">eDIS Address Code Reference Data</a> for province district codes.<br><br><span class="tablenote"><b>Note:</b> This field is always returned, but will show as null or have an empty value if not defined/applicable.</span>
    province: Optional[str] = None
    # The status of the shipment.
    status: Optional[str] = None
    # The tracking number specified in the request.
    tracking_number: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetTrackingDetailResponsesData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetTrackingDetailResponsesData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetTrackingDetailResponsesData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "city": lambda n : setattr(self, 'city', n.get_str_value()),
            "country": lambda n : setattr(self, 'country', n.get_str_value()),
            "descriptionEn": lambda n : setattr(self, 'description_en', n.get_str_value()),
            "descriptionZh": lambda n : setattr(self, 'description_zh', n.get_str_value()),
            "district": lambda n : setattr(self, 'district', n.get_str_value()),
            "eventPostalCode": lambda n : setattr(self, 'event_postal_code', n.get_str_value()),
            "eventTime": lambda n : setattr(self, 'event_time', n.get_str_value()),
            "province": lambda n : setattr(self, 'province', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_str_value()),
            "trackingNumber": lambda n : setattr(self, 'tracking_number', n.get_str_value()),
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
        writer.write_str_value("country", self.country)
        writer.write_str_value("descriptionEn", self.description_en)
        writer.write_str_value("descriptionZh", self.description_zh)
        writer.write_str_value("district", self.district)
        writer.write_str_value("eventPostalCode", self.event_postal_code)
        writer.write_str_value("eventTime", self.event_time)
        writer.write_str_value("province", self.province)
        writer.write_str_value("status", self.status)
        writer.write_str_value("trackingNumber", self.tracking_number)
        writer.write_additional_data_value(self.additional_data)
    

