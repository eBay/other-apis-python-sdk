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
    from .account_type_enum import AccountTypeEnum
    from .business_account import BusinessAccount
    from .individual_account import IndividualAccount
    from .marketplace_id_enum import MarketplaceIdEnum
    from .user_status_enum import UserStatusEnum

@dataclass
class UserResponse(AdditionalDataHolder, Parsable):
    """
    The type that defines the fields for the <b>getUser</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Indicates the user account type. This is determined when the user registers with eBay. If they register for a business account, this value will be <code>BUSINESS</code>. If they register for a private account, this value will be <code>INDIVIDUAL</code>. This designation is required by the tax laws in the following countries:   <ul><li>EBAY_AT</li><li>EBAY_BE</li><li>EBAY_CH</li><li>EBAY_DE</li><li>EBAY_ES</li><li>EBAY_FR</li><li>EBAY_GB</li><li>EBAY_IE</li><li>EBAY_IT</li><li>EBAY_PL</li></ul> <br /><b> Valid Values:</b> <code>BUSINESS</code> or <code>INDIVIDUAL</code> <br /><br />Code so that your app gracefully handles any future changes to this list.
    account_type: Optional[AccountTypeEnum] = None
    # The container that returns the business account information of the user.
    business_account: Optional[BusinessAccount] = None
    # The account information of the user.
    individual_account: Optional[IndividualAccount] = None
    # The unique identifier for the eBay marketplace in which the user registered their account.
    registration_marketplace_id: Optional[MarketplaceIdEnum] = None
    # The current status of the user's eBay account, such as whether it is confirmed, unconfirmed, on hold, or undetermined.
    status: Optional[UserStatusEnum] = None
    # The eBay immutable user ID of the user's account and can always be used to identify the user.
    user_id: Optional[str] = None
    # The user name, which was specified by the user when they created the account. <br /><br /><span class="tablenote"><b>Note: </b> This value can be changed by the user.</span><br><span class="tablenote"><b>Note:</b> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html">Data Handling Compliance</a>. </span>
    username: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UserResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UserResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UserResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .account_type_enum import AccountTypeEnum
        from .business_account import BusinessAccount
        from .individual_account import IndividualAccount
        from .marketplace_id_enum import MarketplaceIdEnum
        from .user_status_enum import UserStatusEnum

        from .account_type_enum import AccountTypeEnum
        from .business_account import BusinessAccount
        from .individual_account import IndividualAccount
        from .marketplace_id_enum import MarketplaceIdEnum
        from .user_status_enum import UserStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "accountType": lambda n : setattr(self, 'account_type', n.get_enum_value(AccountTypeEnum)),
            "businessAccount": lambda n : setattr(self, 'business_account', n.get_object_value(BusinessAccount)),
            "individualAccount": lambda n : setattr(self, 'individual_account', n.get_object_value(IndividualAccount)),
            "registrationMarketplaceId": lambda n : setattr(self, 'registration_marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(UserStatusEnum)),
            "userId": lambda n : setattr(self, 'user_id', n.get_str_value()),
            "username": lambda n : setattr(self, 'username', n.get_str_value()),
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
        writer.write_enum_value("accountType", self.account_type)
        writer.write_object_value("businessAccount", self.business_account)
        writer.write_object_value("individualAccount", self.individual_account)
        writer.write_enum_value("registrationMarketplaceId", self.registration_marketplace_id)
        writer.write_enum_value("status", self.status)
        writer.write_str_value("userId", self.user_id)
        writer.write_str_value("username", self.username)
        writer.write_additional_data_value(self.additional_data)
    

