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
class GetLabelListResponsesData(AdditionalDataHolder, Parsable):
    """
    This type defines the response payload for the <b>getLabels</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The base 64 string value for a shipping label.<br><br>This string value can be converted to a PDF file.
    base64_str: Optional[str] = None
    # A message relating to the status of the shipping label retrieval process.
    message: Optional[str] = None
    # The result code detailing the results of the shipping label retrieval process.<br><br>For example, a result code of <code>200</code> indicates that at least one shipping label was successfully retrieved.
    result_code: Optional[str] = None
    # The tracking number for which the shipping label is being retrieved.
    tracking_number: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetLabelListResponsesData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetLabelListResponsesData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetLabelListResponsesData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "base64Str": lambda n : setattr(self, 'base64_str', n.get_str_value()),
            "message": lambda n : setattr(self, 'message', n.get_str_value()),
            "resultCode": lambda n : setattr(self, 'result_code', n.get_str_value()),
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
        writer.write_str_value("base64Str", self.base64_str)
        writer.write_str_value("message", self.message)
        writer.write_str_value("resultCode", self.result_code)
        writer.write_str_value("trackingNumber", self.tracking_number)
        writer.write_additional_data_value(self.additional_data)
    

