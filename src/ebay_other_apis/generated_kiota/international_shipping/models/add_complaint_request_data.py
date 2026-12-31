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
    from .complaint_type_enum import ComplaintTypeEnum

@dataclass
class AddComplaintRequestData(AdditionalDataHolder, Parsable):
    """
    This type specifies the information included in a complaint request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array specifies a list of packages, specified by their <b>packageId</b>, affected by the issue causing the complaint.<br><br>Package ID values are returned when creating a package through the <a href="/develop/api/sell/edelivery_international_shipping_api#sell-edelivery_international_shipping_api-package-createpackage">createPackage</a> method<br><br>This array is required if the complaint being filed is for a missing package.
    affected_packages: Optional[list[str]] = None
    # The date on which the issue associated with the complaint occurred.<br><br><b>Format:</b> <code>YYYY-MM-DDTHH:MM:SS.SSSZ</code> 
    complaint_date: Optional[str] = None
    # This string specifies the reason the complaint was filed.<br><br><b>Max length</b>: 200 characters
    complaint_reason: Optional[str] = None
    # The type of complaint being filed.<br><br><b>Valid values</b>:<ul><li><code>ABNORMAL_COLLECTION_COMPLAINT</code></li><li><code>ABNORMAL_PICKUP_COMPLAINT</code></li><li><code>LOST_PACKAGE_COMPLAINT</code></li></ul>
    complaint_type: Optional[ComplaintTypeEnum] = None
    # The unique identifier of the address associated with the complaint.<br><br>This field is required if the complaint being filed is associated with a specific address.
    preference_id: Optional[int] = None
    # A remark to the seller themselves.
    remark: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AddComplaintRequestData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AddComplaintRequestData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AddComplaintRequestData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .complaint_type_enum import ComplaintTypeEnum

        from .complaint_type_enum import ComplaintTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "affectedPackages": lambda n : setattr(self, 'affected_packages', n.get_collection_of_primitive_values(str)),
            "complaintDate": lambda n : setattr(self, 'complaint_date', n.get_str_value()),
            "complaintReason": lambda n : setattr(self, 'complaint_reason', n.get_str_value()),
            "complaintType": lambda n : setattr(self, 'complaint_type', n.get_enum_value(ComplaintTypeEnum)),
            "preferenceId": lambda n : setattr(self, 'preference_id', n.get_int_value()),
            "remark": lambda n : setattr(self, 'remark', n.get_str_value()),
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
        writer.write_collection_of_primitive_values("affectedPackages", self.affected_packages)
        writer.write_str_value("complaintDate", self.complaint_date)
        writer.write_str_value("complaintReason", self.complaint_reason)
        writer.write_enum_value("complaintType", self.complaint_type)
        writer.write_int_value("preferenceId", self.preference_id)
        writer.write_str_value("remark", self.remark)
        writer.write_additional_data_value(self.additional_data)
    

