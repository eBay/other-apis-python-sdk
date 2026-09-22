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
    from .create_bundle_request_data import CreateBundleRequestData

@dataclass
class CreateBundleRequest(AdditionalDataHolder, Parsable):
    """
    This type defines the request container of the <b>createBundle</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is used to specify the information needed to create a bundle, such as the consign address associated with the bundle and the tracking numbers of the packages to be included in the bundle.
    bundle: Optional[CreateBundleRequestData] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateBundleRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateBundleRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateBundleRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .create_bundle_request_data import CreateBundleRequestData

        from .create_bundle_request_data import CreateBundleRequestData

        fields: dict[str, Callable[[Any], None]] = {
            "bundle": lambda n : setattr(self, 'bundle', n.get_object_value(CreateBundleRequestData)),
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
        writer.write_object_value("bundle", self.bundle)
        writer.write_additional_data_value(self.additional_data)
    

