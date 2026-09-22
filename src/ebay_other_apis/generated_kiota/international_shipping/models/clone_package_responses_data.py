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
    from .amount import Amount

@dataclass
class ClonePackageResponsesData(AdditionalDataHolder, Parsable):
    """
    This type specifies the package ID, payment cost, tracking number, and last-mile tracking number (if applicable) for the cloned package.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The last-mile tracking number of the package.<br><br>This field is only returned if the last-mile tracking number is provided by the carrier.
    last_mile_tracking_number: Optional[str] = None
    # The unique identifier of the package. A new <b>packageId</b> value is generated when a package is cloned.
    package_id: Optional[str] = None
    # The payment cost for the package.
    payment_cost: Optional[Amount] = None
    # The tracking number for the cloned package.
    tracking_number: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClonePackageResponsesData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClonePackageResponsesData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClonePackageResponsesData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "lastMileTrackingNumber": lambda n : setattr(self, 'last_mile_tracking_number', n.get_str_value()),
            "packageId": lambda n : setattr(self, 'package_id', n.get_str_value()),
            "paymentCost": lambda n : setattr(self, 'payment_cost', n.get_object_value(Amount)),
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
        writer.write_str_value("lastMileTrackingNumber", self.last_mile_tracking_number)
        writer.write_str_value("packageId", self.package_id)
        writer.write_object_value("paymentCost", self.payment_cost)
        writer.write_str_value("trackingNumber", self.tracking_number)
        writer.write_additional_data_value(self.additional_data)
    

