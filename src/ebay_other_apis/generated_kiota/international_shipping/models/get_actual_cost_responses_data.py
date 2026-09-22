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
class GetActualCostResponsesData(AdditionalDataHolder, Parsable):
    """
    This type defines the actual weight, cost, and additional information of a specified package or packages.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The actual weight of the package in grams.
    actual_weight: Optional[float] = None
    # This container specifies the total monetary amount of the actual cost of the package. 
    amount: Optional[Amount] = None
    # The time the seller was charged for the actual cost of the package in UTC format.
    billing_time: Optional[str] = None
    # The two-digit charge mode for the package.<br><br><b>Valid values</b>:<ul><li><code>01</code>: Actual weight</li><li><code>02</code>: Additional dimension weight</li><li><code>03</code>: Charged by lite mode</li></ul>
    charge_mode: Optional[str] = None
    # The weight, in grams, charged for when shipping the package.
    charge_weight: Optional[float] = None
    # The two-digit cost type of the package. This field indicates any fees associated with the package.<br><br>The following values are the typical cost types returned through this field. If an undocumented cost type is returned, check the logistic provider's website for the latest values:<br><ul><li><code>01</code>: Shipping fee</li><li><code>02</code>: Domestic</li><li><code>03</code>: Return fee</li><li><code>04</code>: Domestic burning fee</li><li><code>05</code>: Custom collected fee</li><li><code>06</code>: Weight gap fee</li><li><code>07</code>: Duplication compensation</li></ul>
    cost_type: Optional[str] = None
    # A seller-defined message to the buyer regarding the transaction.<br><br><span class="tablenote"><b>Note:</b> This field is always returned, but will show as null or have an empty value if not defined/applicable.</span>
    message: Optional[str] = None
    # A remark to the seller themselves.<br><br><span class="tablenote"><b>Note:</b> This field is always returned, but will show as null or have an empty value if not defined/applicable.</span>
    remark: Optional[str] = None
    # The result code associated with the call.<br><br>For example, a result code of <code>200</code> indicates that the call was a success.
    result_code: Optional[str] = None
    # The size of the package in centimeters. This value is returned in Length*Width*Height format.
    size: Optional[str] = None
    # The tracking number associated with the package.
    tracking_number: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetActualCostResponsesData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetActualCostResponsesData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetActualCostResponsesData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "actualWeight": lambda n : setattr(self, 'actual_weight', n.get_float_value()),
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(Amount)),
            "billingTime": lambda n : setattr(self, 'billing_time', n.get_str_value()),
            "chargeMode": lambda n : setattr(self, 'charge_mode', n.get_str_value()),
            "chargeWeight": lambda n : setattr(self, 'charge_weight', n.get_float_value()),
            "costType": lambda n : setattr(self, 'cost_type', n.get_str_value()),
            "message": lambda n : setattr(self, 'message', n.get_str_value()),
            "remark": lambda n : setattr(self, 'remark', n.get_str_value()),
            "resultCode": lambda n : setattr(self, 'result_code', n.get_str_value()),
            "size": lambda n : setattr(self, 'size', n.get_str_value()),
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
        writer.write_float_value("actualWeight", self.actual_weight)
        writer.write_object_value("amount", self.amount)
        writer.write_str_value("billingTime", self.billing_time)
        writer.write_str_value("chargeMode", self.charge_mode)
        writer.write_float_value("chargeWeight", self.charge_weight)
        writer.write_str_value("costType", self.cost_type)
        writer.write_str_value("message", self.message)
        writer.write_str_value("remark", self.remark)
        writer.write_str_value("resultCode", self.result_code)
        writer.write_str_value("size", self.size)
        writer.write_str_value("trackingNumber", self.tracking_number)
        writer.write_additional_data_value(self.additional_data)
    

