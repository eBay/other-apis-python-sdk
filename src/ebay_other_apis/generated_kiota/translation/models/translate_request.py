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
    from .translation_context_enum import TranslationContextEnum

@dataclass
class TranslateRequest(AdditionalDataHolder, Parsable):
    """
    This is the base type of the <b>translate</b> method request payload.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The language of the input text to be translated. Not all <b>LanguageEnum</b> values are supported in this field. For a full list of supported language pairings, see the Supported languages <a href="https://developer.ebay.com/develop/guides-v2/other-apis/other-apis-guide#supported-languages" target="_blank ">table</a>.
    from_: Optional[LanguageEnum] = None
    # The input text to translate. The maximum number of characters permitted is determined by the <b>translationContext</b> value:<ul><li><code>ITEM_TITLE</code>: 1000 characters maximum</li><li><code>ITEM_DESCRIPTION</code>: 20,000 characters maximum.<br><span class="tablenote"><b>Note:</b> When translating <code>ITEM_DESCRIPTION</code> text, HTML/CSS markup and links can be included and will not count toward this 20,000 character limit.</span></li></ul><span class="tablenote"><b>Note:</b> Currently, only one input string can be translated per API call. Support for multiple continuous text strings are expected in the future.</span>
    text: Optional[list[str]] = None
    # The target language for the translation of the input text. Not all <b>LanguageEnum</b> values are supported in this field. For a full list of supported language pairings, see the Supported languages <a href="https://developer.ebay.com/develop/guides-v2/other-apis/other-apis-guide#supported-languages" target="_blank ">table</a>.
    to: Optional[LanguageEnum] = None
    # Input the listing entity to be translated.<br><br><b>Valid Values:</b> <code>ITEM_TITLE</code> and <code>ITEM_DESCRIPTION</code></p>
    translation_context: Optional[TranslationContextEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TranslateRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TranslateRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TranslateRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .language_enum import LanguageEnum
        from .translation_context_enum import TranslationContextEnum

        from .language_enum import LanguageEnum
        from .translation_context_enum import TranslationContextEnum

        fields: dict[str, Callable[[Any], None]] = {
            "from": lambda n : setattr(self, 'from_', n.get_enum_value(LanguageEnum)),
            "text": lambda n : setattr(self, 'text', n.get_collection_of_primitive_values(str)),
            "to": lambda n : setattr(self, 'to', n.get_enum_value(LanguageEnum)),
            "translationContext": lambda n : setattr(self, 'translation_context', n.get_enum_value(TranslationContextEnum)),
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
        writer.write_collection_of_primitive_values("text", self.text)
        writer.write_enum_value("to", self.to)
        writer.write_enum_value("translationContext", self.translation_context)
        writer.write_additional_data_value(self.additional_data)
    

