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
    from .vero_reported_violation_status_enum import VeroReportedViolationStatusEnum

@dataclass
class ReportedViolation(AdditionalDataHolder, Parsable):
    """
    This type defines the reported content, identifiers, and status of a VeRO report. If applicable, a reason for report failure is also returned.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the listing, live event, or video that is being reported for copyright, trademark, or intellectual right infringement.
    id: Optional[str] = None
    # This text explanation is submitted by eBay when the submission of a VeRO Report has failed or was blocked.<br><br>This field is conditionally returned if the <b>status</b> value of the report is <code>CLARIFICATION_REQUIRED</code> or <code>SUBMISSION_FAILED</code>.
    reason_for_failure: Optional[str] = None
    # The current status of the VeRO reported item.
    status: Optional[VeroReportedViolationStatusEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReportedViolation:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReportedViolation
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReportedViolation()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .vero_reported_violation_status_enum import VeroReportedViolationStatusEnum

        from .vero_reported_violation_status_enum import VeroReportedViolationStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "reasonForFailure": lambda n : setattr(self, 'reason_for_failure', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(VeroReportedViolationStatusEnum)),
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
        writer.write_str_value("id", self.id)
        writer.write_str_value("reasonForFailure", self.reason_for_failure)
        writer.write_enum_value("status", self.status)
        writer.write_additional_data_value(self.additional_data)
    

