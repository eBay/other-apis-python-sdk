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
    from .report_type_enum import ReportTypeEnum
    from .report_violation_details import ReportViolationDetails

@dataclass
class ReportVeroViolationRequest(AdditionalDataHolder, Parsable):
    """
    This type defines the request fields used in the <b>reportVeroViolation</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The reporter's public email through which they wish to be contacted.
    contact_email: Optional[str] = None
    # The type of content being reported.
    report_type: Optional[ReportTypeEnum] = None
    # This array can be used to report one or more eBay items, live events, or shoppable videos that are allegedly violating the product owner's copyright, trademark, or intellectual property rights.
    report_violations: Optional[list[ReportViolationDetails]] = None
    # The VeRO Portal username of the reporter submitting the report. This is the username (an email address) the reporter uses to log in to the VeRO Portal.<br><br>The reporter must be an active, approved VeRO Portal user with API reporting enabled and authorized for the <b>rightsOwnerId</b>. This field identifies the reporter; it does not replace OAuth authentication.
    reporter_id: Optional[str] = None
    # The API Rights Owner ID of the rights owner whose intellectual property is the subject of the report, in the form <code>A-</code> followed by 9 digits.<br><br>In the VeRO Portal, go to Settings &gt; Relationship to find the API Rights Owner ID for each rights owner you are authorized to report for.<br><br>Agents and third-party reporters must send the ID of the rights owner they are reporting for, not their own. A reporter can be authorized for more than one rights owner, and each <b>reporterId</b> and <b>rightsOwnerId</b> pair is checked for authorization.
    rights_owner_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReportVeroViolationRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReportVeroViolationRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReportVeroViolationRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .report_type_enum import ReportTypeEnum
        from .report_violation_details import ReportViolationDetails

        from .report_type_enum import ReportTypeEnum
        from .report_violation_details import ReportViolationDetails

        fields: dict[str, Callable[[Any], None]] = {
            "contactEmail": lambda n : setattr(self, 'contact_email', n.get_str_value()),
            "reportType": lambda n : setattr(self, 'report_type', n.get_enum_value(ReportTypeEnum)),
            "reportViolations": lambda n : setattr(self, 'report_violations', n.get_collection_of_object_values(ReportViolationDetails)),
            "reporterId": lambda n : setattr(self, 'reporter_id', n.get_str_value()),
            "rightsOwnerId": lambda n : setattr(self, 'rights_owner_id', n.get_str_value()),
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
        writer.write_str_value("contactEmail", self.contact_email)
        writer.write_enum_value("reportType", self.report_type)
        writer.write_collection_of_object_values("reportViolations", self.report_violations)
        writer.write_str_value("reporterId", self.reporter_id)
        writer.write_str_value("rightsOwnerId", self.rights_owner_id)
        writer.write_additional_data_value(self.additional_data)
    

