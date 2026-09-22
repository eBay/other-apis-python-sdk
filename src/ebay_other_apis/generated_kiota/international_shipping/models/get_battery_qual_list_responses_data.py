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
    from .battery_qual_responses import BatteryQualResponses

@dataclass
class GetBatteryQualListResponsesData(AdditionalDataHolder, Parsable):
    """
    This type defines the fields in a paginated result set of battery qualifications associated with a seller's eDIS account. The response consists of 0 or more sequenced pages that are returned from the complete result set, where each page consists of 0 or more items.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The URL to the current page of the result set.
    href: Optional[str] = None
    # The value of the <b>limit</b> parameter submitted in the request.
    limit: Optional[int] = None
    # The URI for the next page of results. This value is returned if there is an additional page of results to return from the result set.
    next: Optional[str] = None
    # The value of the <b>offset</b> parameter submitted in the request.
    offset: Optional[int] = None
    # The URI for the previous page of results. This is returned if there is a previous page of results from the result set.
    prev: Optional[str] = None
    # This array returns information about each battery qualification associated with an eDIS account, such as the battery type, qualification name, and expiration date.
    qualifications: Optional[list[BatteryQualResponses]] = None
    # The total number of results that match the input criteria.
    total: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetBatteryQualListResponsesData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetBatteryQualListResponsesData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetBatteryQualListResponsesData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .battery_qual_responses import BatteryQualResponses

        from .battery_qual_responses import BatteryQualResponses

        fields: dict[str, Callable[[Any], None]] = {
            "href": lambda n : setattr(self, 'href', n.get_str_value()),
            "limit": lambda n : setattr(self, 'limit', n.get_int_value()),
            "next": lambda n : setattr(self, 'next', n.get_str_value()),
            "offset": lambda n : setattr(self, 'offset', n.get_int_value()),
            "prev": lambda n : setattr(self, 'prev', n.get_str_value()),
            "qualifications": lambda n : setattr(self, 'qualifications', n.get_collection_of_object_values(BatteryQualResponses)),
            "total": lambda n : setattr(self, 'total', n.get_int_value()),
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
        writer.write_str_value("href", self.href)
        writer.write_int_value("limit", self.limit)
        writer.write_str_value("next", self.next)
        writer.write_int_value("offset", self.offset)
        writer.write_str_value("prev", self.prev)
        writer.write_collection_of_object_values("qualifications", self.qualifications)
        writer.write_int_value("total", self.total)
        writer.write_additional_data_value(self.additional_data)
    

