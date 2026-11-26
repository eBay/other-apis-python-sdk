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
    from .additional_sku_info import AdditionalSkuInfo
    from .amount import Amount
    from .exemption_type_enum import ExemptionTypeEnum
    from .f_d_c_sku_request import FDCSkuRequest
    from .li_battery_type_enum import LiBatteryTypeEnum

@dataclass
class SkuRequest(AdditionalDataHolder, Parsable):
    """
    This type specifies information relating to the SKU item in a package.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Additional SKU information.
    additional_sku_info: Optional[list[AdditionalSkuInfo]] = None
    # The unique identifier of a CPSC profile.
    cpsc_profile_id: Optional[str] = None
    # The unique identifier of the battery's electric qualification, which indicates that the battery has a certificate of approval for global shipping.<br><br>This value is returned in the <a href="/develop/api/sell/edelivery_international_shipping_api#sell-edelivery_international_shipping_api-battery_qualifications-getbatteryqualifications">getBatteryQualifications</a> method.
    elec_qualification_id: Optional[str] = None
    # The exemption type associated with the CPSC profile.
    exemption_type: Optional[ExemptionTypeEnum] = None
    # This array lists the FDC SKUs associated with the item. An FDC SKU is the SKU label in a forward deployment center.<div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> Please contact customer service before using these fields.</p></div>
    fdc_skus: Optional[list[FDCSkuRequest]] = None
    # The height of the item in centimeters.
    height: Optional[float] = None
    # This boolean indicates if the item contains a battery.
    is_li_battery: Optional[bool] = None
    # The length of the item in centimeters.
    length: Optional[float] = None
    # If the item contains a battery, this field indicates the type of battery the item contains.
    li_battery_type: Optional[LiBatteryTypeEnum] = None
    # The English name of the item.
    name_en: Optional[str] = None
    # The Chinese name of the item.
    name_zh: Optional[str] = None
    # The country of origin of the item.
    origin: Optional[str] = None
    # The declared price of the item.
    price: Optional[Amount] = None
    # A remark to the seller themselves.
    remark: Optional[str] = None
    # The stock keeping unit (SKU) identifier of the item.
    sku_number: Optional[str] = None
    # The Harmonized System code for custom declaration. This value declares the category of the item..
    tariff_code: Optional[str] = None
    # The weight of the item in grams.
    weight: Optional[float] = None
    # The width of the item in centimeters.
    width: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SkuRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SkuRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SkuRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .additional_sku_info import AdditionalSkuInfo
        from .amount import Amount
        from .exemption_type_enum import ExemptionTypeEnum
        from .f_d_c_sku_request import FDCSkuRequest
        from .li_battery_type_enum import LiBatteryTypeEnum

        from .additional_sku_info import AdditionalSkuInfo
        from .amount import Amount
        from .exemption_type_enum import ExemptionTypeEnum
        from .f_d_c_sku_request import FDCSkuRequest
        from .li_battery_type_enum import LiBatteryTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "additionalSkuInfo": lambda n : setattr(self, 'additional_sku_info', n.get_collection_of_object_values(AdditionalSkuInfo)),
            "cpscProfileId": lambda n : setattr(self, 'cpsc_profile_id', n.get_str_value()),
            "elecQualificationId": lambda n : setattr(self, 'elec_qualification_id', n.get_str_value()),
            "exemptionType": lambda n : setattr(self, 'exemption_type', n.get_enum_value(ExemptionTypeEnum)),
            "fdcSkus": lambda n : setattr(self, 'fdc_skus', n.get_collection_of_object_values(FDCSkuRequest)),
            "height": lambda n : setattr(self, 'height', n.get_float_value()),
            "isLiBattery": lambda n : setattr(self, 'is_li_battery', n.get_bool_value()),
            "length": lambda n : setattr(self, 'length', n.get_float_value()),
            "liBatteryType": lambda n : setattr(self, 'li_battery_type', n.get_enum_value(LiBatteryTypeEnum)),
            "nameEn": lambda n : setattr(self, 'name_en', n.get_str_value()),
            "nameZh": lambda n : setattr(self, 'name_zh', n.get_str_value()),
            "origin": lambda n : setattr(self, 'origin', n.get_str_value()),
            "price": lambda n : setattr(self, 'price', n.get_object_value(Amount)),
            "remark": lambda n : setattr(self, 'remark', n.get_str_value()),
            "skuNumber": lambda n : setattr(self, 'sku_number', n.get_str_value()),
            "tariffCode": lambda n : setattr(self, 'tariff_code', n.get_str_value()),
            "weight": lambda n : setattr(self, 'weight', n.get_float_value()),
            "width": lambda n : setattr(self, 'width', n.get_float_value()),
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
        writer.write_collection_of_object_values("additionalSkuInfo", self.additional_sku_info)
        writer.write_str_value("cpscProfileId", self.cpsc_profile_id)
        writer.write_str_value("elecQualificationId", self.elec_qualification_id)
        writer.write_enum_value("exemptionType", self.exemption_type)
        writer.write_collection_of_object_values("fdcSkus", self.fdc_skus)
        writer.write_float_value("height", self.height)
        writer.write_bool_value("isLiBattery", self.is_li_battery)
        writer.write_float_value("length", self.length)
        writer.write_enum_value("liBatteryType", self.li_battery_type)
        writer.write_str_value("nameEn", self.name_en)
        writer.write_str_value("nameZh", self.name_zh)
        writer.write_str_value("origin", self.origin)
        writer.write_object_value("price", self.price)
        writer.write_str_value("remark", self.remark)
        writer.write_str_value("skuNumber", self.sku_number)
        writer.write_str_value("tariffCode", self.tariff_code)
        writer.write_float_value("weight", self.weight)
        writer.write_float_value("width", self.width)
        writer.write_additional_data_value(self.additional_data)
    

