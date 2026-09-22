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
    from .language_enum import LanguageEnum
    from .translation import Translation

@dataclass
class TranslateResponse(AdditionalDataHolder, Parsable):
    """
    This is the base type of the <b>translate</b> method response payload.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The enumeration value indicates the language of the input text.
    from_: Optional[LanguageEnum] = None
    # The enumeration value indicates the language of the translated text.
    to: Optional[LanguageEnum] = None
    # An array showing the input and translated text. Only one input string can be translated at this time. Support for multiple continuous text strings are expected in the future.
    translations: Optional[list[Translation]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TranslateResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TranslateResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TranslateResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .language_enum import LanguageEnum
        from .translation import Translation

        from .language_enum import LanguageEnum
        from .translation import Translation

        fields: dict[str, Callable[[Any], None]] = {
            "from": lambda n : setattr(self, 'from_', n.get_enum_value(LanguageEnum)),
            "to": lambda n : setattr(self, 'to', n.get_enum_value(LanguageEnum)),
            "translations": lambda n : setattr(self, 'translations', n.get_collection_of_object_values(Translation)),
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
        writer.write_enum_value("from", self.from_)
        writer.write_enum_value("to", self.to)
        writer.write_collection_of_object_values("translations", self.translations)
        writer.write_additional_data_value(self.additional_data)
    

