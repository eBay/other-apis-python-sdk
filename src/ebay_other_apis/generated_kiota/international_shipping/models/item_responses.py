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
    from .sku_request import SkuRequest

@dataclass
class ItemResponses(AdditionalDataHolder, Parsable):
    """
    This type defines item information for items in a package.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The buyer's eBay ID.<br><br><span class="tablenote"><b>Note:</b> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>. </span>
    buyer_id: Optional[str] = None
    # The buyer's tax ID.
    buyer_tax_id: Optional[str] = None
    # The buyer's tax type.
    buyer_tax_type: Optional[str] = None
    # If returned as <code>true</code>, this boolean indicates that eBay will collect tax for the corresponding line item, and remit the tax to the taxing authority of the buyer's residence. 
    ebay_collect_and_remit_tax: Optional[bool] = None
    # The value of the collect and remit tax for the corresponding line item. This field is only returned if collect and remit tax is applied to the line item. 
    ebay_collect_and_remit_taxes_value: Optional[str] = None
    # The buyer's eBay email address.
    email: Optional[str] = None
    # The seller created title of the item.
    item_title: Optional[str] = None
    # The unique identifier of the eBay listing associated with the item.
    listing_id: Optional[str] = None
    # The buyer's eBay message.
    message: Optional[str] = None
    # The unique identifier of the eBay order that the line item belongs to.
    order_id: Optional[str] = None
    # The unique identifier of an eBay order line item.
    order_line_item: Optional[str] = None
    # The buyer's PayPal email address.
    pay_pal_email: Optional[str] = None
    # The buyer's PayPal message
    pay_pal_message: Optional[str] = None
    # The date and time that the payment was received by the seller. This timestamp is returned in ISO 8601 format, which uses the 24-hour Universal Coordinated Time (UTC) clock.
    payment_date: Optional[str] = None
    # The quantity of the line item shipped with the package.
    posted_quantity: Optional[int] = None
    # The unique identifier of the eBay site in which the order occurred.
    site_id: Optional[int] = None
    # This container returns SKU-related information relating to the item being shipped in the package.
    sku: Optional[SkuRequest] = None
    # The date the item was sold.
    sold_date: Optional[str] = None
    # The price for which the item was sold.
    sold_price: Optional[Amount] = None
    # The quantity of the line item that was sold.
    sold_quantity: Optional[int] = None
    # The unique identifier of the eBay transaction.
    transaction_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ItemResponses:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ItemResponses
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ItemResponses()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .sku_request import SkuRequest

        from .amount import Amount
        from .sku_request import SkuRequest

        fields: dict[str, Callable[[Any], None]] = {
            "buyerId": lambda n : setattr(self, 'buyer_id', n.get_str_value()),
            "buyerTaxId": lambda n : setattr(self, 'buyer_tax_id', n.get_str_value()),
            "buyerTaxType": lambda n : setattr(self, 'buyer_tax_type', n.get_str_value()),
            "ebayCollectAndRemitTax": lambda n : setattr(self, 'ebay_collect_and_remit_tax', n.get_bool_value()),
            "ebayCollectAndRemitTaxesValue": lambda n : setattr(self, 'ebay_collect_and_remit_taxes_value', n.get_str_value()),
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
            "itemTitle": lambda n : setattr(self, 'item_title', n.get_str_value()),
            "listingId": lambda n : setattr(self, 'listing_id', n.get_str_value()),
            "message": lambda n : setattr(self, 'message', n.get_str_value()),
            "orderId": lambda n : setattr(self, 'order_id', n.get_str_value()),
            "orderLineItem": lambda n : setattr(self, 'order_line_item', n.get_str_value()),
            "payPalEmail": lambda n : setattr(self, 'pay_pal_email', n.get_str_value()),
            "payPalMessage": lambda n : setattr(self, 'pay_pal_message', n.get_str_value()),
            "paymentDate": lambda n : setattr(self, 'payment_date', n.get_str_value()),
            "postedQuantity": lambda n : setattr(self, 'posted_quantity', n.get_int_value()),
            "siteId": lambda n : setattr(self, 'site_id', n.get_int_value()),
            "sku": lambda n : setattr(self, 'sku', n.get_object_value(SkuRequest)),
            "soldDate": lambda n : setattr(self, 'sold_date', n.get_str_value()),
            "soldPrice": lambda n : setattr(self, 'sold_price', n.get_object_value(Amount)),
            "soldQuantity": lambda n : setattr(self, 'sold_quantity', n.get_int_value()),
            "transactionId": lambda n : setattr(self, 'transaction_id', n.get_str_value()),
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
        writer.write_str_value("buyerId", self.buyer_id)
        writer.write_str_value("buyerTaxId", self.buyer_tax_id)
        writer.write_str_value("buyerTaxType", self.buyer_tax_type)
        writer.write_bool_value("ebayCollectAndRemitTax", self.ebay_collect_and_remit_tax)
        writer.write_str_value("ebayCollectAndRemitTaxesValue", self.ebay_collect_and_remit_taxes_value)
        writer.write_str_value("email", self.email)
        writer.write_str_value("itemTitle", self.item_title)
        writer.write_str_value("listingId", self.listing_id)
        writer.write_str_value("message", self.message)
        writer.write_str_value("orderId", self.order_id)
        writer.write_str_value("orderLineItem", self.order_line_item)
        writer.write_str_value("payPalEmail", self.pay_pal_email)
        writer.write_str_value("payPalMessage", self.pay_pal_message)
        writer.write_str_value("paymentDate", self.payment_date)
        writer.write_int_value("postedQuantity", self.posted_quantity)
        writer.write_int_value("siteId", self.site_id)
        writer.write_object_value("sku", self.sku)
        writer.write_str_value("soldDate", self.sold_date)
        writer.write_object_value("soldPrice", self.sold_price)
        writer.write_int_value("soldQuantity", self.sold_quantity)
        writer.write_str_value("transactionId", self.transaction_id)
        writer.write_additional_data_value(self.additional_data)
    

