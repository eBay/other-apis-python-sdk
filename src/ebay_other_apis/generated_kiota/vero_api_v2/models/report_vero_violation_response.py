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
    from .vero_report_status_enum import VeroReportStatusEnum

@dataclass
class ReportVeroViolationResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the response fields used in the <b>reportVeroViolation</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the VeRO report that the item violations have been added to.<br><br><span class="tablenote"><b>Note:</b> Sellers should keep track of the returned <b>veroReportId</b>, as there is no programmatic way to retrieve this value at this time.</span>
    vero_report_id: Optional[str] = None
    # The processing status of the requested VeRO report.
    vero_report_status: Optional[VeroReportStatusEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReportVeroViolationResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReportVeroViolationResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReportVeroViolationResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .vero_report_status_enum import VeroReportStatusEnum

        from .vero_report_status_enum import VeroReportStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "veroReportId": lambda n : setattr(self, 'vero_report_id', n.get_str_value()),
            "veroReportStatus": lambda n : setattr(self, 'vero_report_status', n.get_enum_value(VeroReportStatusEnum)),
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
        writer.write_str_value("veroReportId", self.vero_report_id)
        writer.write_enum_value("veroReportStatus", self.vero_report_status)
        writer.write_additional_data_value(self.additional_data)
    

