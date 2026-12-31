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

from typing import Optional

from pydantic import Field

from .base_model import BaseModel
from .enums import (
    BulkDataTransferThresholdsMetricType,
    ContinentCode,
    ContractCancellationSellerReasonInput,
    ContractCancellationSortField,
    ContractCancellationStatusFilterPreset,
    CountryAlpha2Code,
    CrossBorderTradingRegion,
    CurrencyAlpha3Code,
    DistanceUnit,
    EndListingReason,
    ExternalProductIdentifierEnum,
    ItemCommitmentsDateType,
    ItemCommitmentsSortField,
    ListingDaysCode,
    ListingDurationInDays,
    ListingFormatType,
    ListingMarketplace,
    ListingMinimumAdvertisedPriceExposure,
    ListingPackageType,
    ListingPaymentMethod,
    ListingRefundMethod,
    ListingShippingType,
    ListingTimeDuration,
    MeasurementSystem,
    NegotiationCreatorRoleFilter,
    NegotiationStatusFilter,
    OfflineReturnLabelChannelInput,
    OperationMode,
    OrderInquiryFilterPreset,
    OrderInquirySortField,
    OrderReturnFilterPreset,
    OrderReturnSortField,
    OrdersDateType,
    OrdersSortField,
    PolicyFramework,
    PurchaseQuoteDateType,
    PurchaseQuoteSortField,
    ReturnPreferenceStatus,
    ReturnReasonInput,
    ReturnResponseStrategyInput,
    ReturnRuleLogicalOperator,
    ReturnToAddressRoutingStrategyInput,
    SecondChanceListingDurationInDays,
    SellerListingSortFieldEnum,
    SellerShippingRegionCode,
    SortOrder,
    TagUpdateAction,
    UserFeedbackTimeDuration,
    UserSavedSellersSort,
    WithholdReturnRefundReasonInput,
)


class AcceptOfferInput(BaseModel):
    """The base request type for the **acceptOffer** method. This type defines the input information needed for accepting an active offer. This includes the item ID and offer ID associated with the offer being accepted, as well as an optional message accompanying the acceptance that can be used to express appreciation for the buyer or provide additional context."""

    item_id: str = Field(alias="itemId")
    "The unique identifier of the purchasable item for which the offer is being accepted."
    message: Optional[str] = None
    "An optional message to accompany the acceptance of the offer. This message will be visible to the seller and can be used to express appreciation for the buyer or provide additional context.\n\n**Maximum length**: 250 characters"
    offer_id: str = Field(alias="offerId")
    "The unique identifier of the offer being accepted. The offer must have 'PENDING' status and the user must be authorized to accept it."


class AddressInput(BaseModel):
    """This type is used to provide the alternative shipping address for a buyer when using the **requestPurchaseQuote** mutation."""

    address_line_1: Optional[str] = Field(alias="addressLine1", default=None)
    "The first line of the street address.\n\n**Maximum length**: 100 characters"
    address_line_2: Optional[str] = Field(alias="addressLine2", default=None)
    "This optional field is used to provide the second line of the street address if applicable. The second line of the street address is generally used to provide apartment or suite number.\n\n**Maximum length**: 100 characters"
    city: Optional[str] = None
    "The city of the street address.\n\n**Maximum length**: 50 characters"
    country: Optional[str] = None
    "The two-letter code representing the country of the street address."
    email: Optional[str] = None
    "The email address associated with the buyer (if applicable). A valid email format must be used.\n\n**Maximum length**: 254 characters"
    phone: Optional[str] = None
    "The phone number associated with the street address (if applicable).\n\n**Note**: The value must consist of numeric characters and may include symbols such as +, -, and spaces.\n\n**Maximum length**: 20 characters"
    postal_code: Optional[str] = Field(alias="postalCode", default=None)
    "The postal code of the street address.\n\n**Maximum length**: 20 characters"
    state_or_province: Optional[str] = Field(alias="stateOrProvince", default=None)
    "The state or province of the street address.\n\n**Maximum length**: 50 characters"


class AddToWatchListInput(BaseModel):
    """The base request type for the **addToWatchList** mutation. This type specifies the items to be added to a user's Watchlist."""

    items_to_add: list["WatchListEntryToAdd"] = Field(alias="itemsToAdd")
    "An array of items to be added to the user's Watchlist.\n\n**Note**: This array must contain at least one item."


class AmountInput(BaseModel):
    """This type is used to express a monetary amount in a specific currency."""

    currency: CurrencyAlpha3Code
    "A three-letter ISO 4217 code that indicates the currency of the amount in the **value** field."
    value: str
    "The monetary amount, in the currency specified by the **currency** field."


class ApiRateLimitsFilterInput(BaseModel):
    """This input type is used to filter rate limits by API context, API name, and rate limit target."""

    api_context: Optional[str] = Field(alias="apiContext", default=None)
    "This field filters results by API context, such as `buy` or `sell`. If this field is omitted, results are not filtered by API context."
    api_name: Optional[str] = Field(alias="apiName", default=None)
    "This field filters results by API name, such as `browse` or `inventory`. If this field is omitted, results are not filtered by API name."
    rate_limit_targets: Optional[list[str]] = Field(
        alias="rateLimitTargets", default=None
    )
    "This array filters results by rate limit target, such as `item_summary.search` or `bulkCreateOrReplaceInventoryItem`. If this field is omitted, results are not filtered by rate limit target."


class AppendSellerReturnResponseRuleInput(BaseModel):
    """This input type defines the payload for the **appendSellerReturnResponseRule** mutation which is used to create a single return-to-address rule. The status of new rule will be `ENABLED` by default."""

    condition_set: "ReturnRuleConditionSetInput" = Field(alias="conditionSet")
    "This object provides business conditions that trigger the rule."
    listing_marketplace: ListingMarketplace = Field(alias="listingMarketplace")
    "This enumerated value is the marketplace where the item is **listed/published** (for example, EBAY_US, EBAY_DE, EBAY_GB). All listings published on this marketplace inherit these preferences."
    name: str
    "The unique name of the rule.\n\n**Requirements:**\n- the name must be unique. No two rules can have the same name.\n- the name must use characters from the following set: [A-Z, a-z, 0-9, hyphen(-), underscore(_), period(.), colon(:), comma(,), apostrophe(')]\n\n**Format**: Alphanumeric\n**Maximum length**: 100 characters"
    response_strategy: ReturnResponseStrategyInput = Field(alias="responseStrategy")
    "This enumerated values indicates the type of the automation return rule response strategy."


class AppendSellerReturnToAddressRuleInput(BaseModel):
    """This input type defines the payload for the **appendSellerReturnToAddressRule** mutation and is used to create a single return location rule. The status of new rule will be `ENABLED` by default.

    **Note**: Any *ReturnToAddress* rules must include **returnAddressRoute**."""

    address_route: "ReturnToAddressRouteInput" = Field(alias="addressRoute")
    "The address routing strategy for returns."
    condition_set: "ReturnRuleConditionSetInput" = Field(alias="conditionSet")
    "This object provides business conditions that trigger the rule."
    listing_marketplace: ListingMarketplace = Field(alias="listingMarketplace")
    "This enumerated value is the marketplace where the item is listed or published (for example, EBAY_US, EBAY_DE, EBAY_UK). All listings published on this marketplace inherit these preferences."
    name: str
    "The unique name of the rule.\n\n**Requirements:**\n- the name must be unique. No two rules can have the same name.\n- the name must use characters from the following set: [A-Z, a-z, 0-9, hyphen(-), underscore(_), period(.), colon(:), comma(,), apostrophe(')]\n\n**Format**: Alphanumeric\n**Maximum length**: 100 characters"


class ApplicationApiRateLimitsInput(BaseModel):
    """This input type is used to filter application-level rate limit queries."""

    filters: Optional[list["ApiRateLimitsFilterInput"]] = None
    "This array provides the filters to apply when retrieving application-level API rate limits."


class ApproveContractCancellationInput(BaseModel):
    """This input type defines the payload for the **approveContractCancellation** mutation. It specifies the contract cancellation to approve and optionally relists all items."""

    cancellation_id: str = Field(alias="cancellationId")
    "The unique identifier of the contract cancellation to approve."
    relist_all_items: bool = Field(alias="relistAllItems", default=False)
    "This boolean field is used to control whether or not to automatically relist all line items from the cancelled purchase quote.\n\n**Note**: This boolean must be `false` if the contract cancellation reason is `OUT_OF_STOCK`.\n\n**Default**: `false`"


class ApproveReturnInput(BaseModel):
    """This input type defines the payload for the **approveReturn** mutation, which allows the seller to approve a return. In order to use this mutation, the user must have permission to access and approve the specified return."""

    approval_note: Optional[str] = Field(alias="approvalNote", default=None)
    "An optional message from the seller to the buyer regarding the overall approval. The message is stored as provided and not localized.\n\n**Maximum length**: 500 characters"
    return_id: str = Field(alias="returnId")
    "The unique identifier of the return request to approve. This must be a valid return request that the user has permission to access and approve."


class AttachReturnShipmentLabelInput(BaseModel):
    """This input type defines the payload for the **attachReturnShipmentLabel** mutation is used to attach label for the return shipment."""

    return_id: str = Field(alias="returnId")
    "The unique identifier of the Return for which the shipping label information is being provided. This must be a valid return ID that the user has permission to access."
    return_shipment_labels: list["ReturnShipmentLabelInput"] = Field(
        alias="returnShipmentLabels"
    )
    "This field is used to provide a return shipment label for the return shipment."


class BiddingActivityFilter(BaseModel):
    """Filters to refine and display a user's bidding activity history."""

    active_after: Optional[str] = Field(alias="activeAfter", default=None)
    "When used in conjunction with `activeBefore`, the **userBiddingActivity** query returns a list of items for which the user has placed bid that have end dates **on or after** this timestamp.\n\n**Note**: If `activeAfter` is not defined, it defaults to the 90 days before the current date.\n\nIf both `activeAfter` and `activeBefore` are omitted, by default the query will return a list of items for which the user has placed a bid within the prior 90-day period that ends when the query is issued.\n\nThis window can be adjusted to last 10 days to fetch items ending within the next 10 days. This will include all active items with some completed items."
    active_before: Optional[str] = Field(alias="activeBefore", default=None)
    "When used in conjunction with `activeAfter`, the **userBiddingActivity** query returns a list of items for which the user has placed bid that have end dates **on or before** this timestamp.\n\n**Note**: If `activeBefore` is not defined, it defaults to the current date.\n\nIf both `activeAfter` and `activeBefore` are omitted, by default the query will return a list of items for which the user has placed a bid within the prior 90-day period that ends when the query is issued.\n\nThis window can be adjusted to last 10 days to fetch items ending within the next 10 days. This will include all active items with some completed items."
    pagination_input: Optional["PageInfoInput"] = Field(
        alias="paginationInput",
        default_factory=lambda: globals()["PageInfoInput"].model_validate(
            {"maxPageSize": 20}
        ),
    )
    "Specifies the maximum number of items displayed on a page when retrieving bidding activity history.\n- Maximum page size: 20 items per request\n- Minimum page size: 1 item per request\n\nBy default, when this parameter is omitted, the `userBiddingActivity` query returns the first 20 results."


class BulkDataTransferThresholdsInput(BaseModel):
    """This input type is used to filter bulk data transfer threshold metrics."""

    api_operations: Optional[list[str]] = Field(alias="apiOperations", default=None)
    "This array filters threshold metrics by API operation. If this field is omitted or empty, the service evaluates all applicable operations for the calling context.\n\n**Examples**: `GetAccount`, `getPayout`, `getPayouts`."
    metric_type: Optional[BulkDataTransferThresholdsMetricType] = Field(
        alias="metricType", default=None
    )
    "This field identifies the metric type used for threshold evaluation. If this field is omitted, the service uses `USER`."
    policy_framework: Optional[PolicyFramework] = Field(
        alias="policyFramework", default=None
    )
    "This field identifies the policy framework used for threshold evaluation. If this field is omitted, the service uses `BULK_DATA_TRANSFER_POLICY`."
    regions: Optional[list[str]] = None
    "This array filters threshold metrics by region. If this field is omitted or empty, the service evaluates all available regions for the calling context.\n\n**Example**: `US`"


class BulkUpdateInventoryInput(BaseModel):
    """This type is used to update the price and/or quantity of items in fixed price listings. Up to four items can be updated in a single **bulkUpdateInventory** mutation."""

    inventory: list["UpdateInventoryInput"]
    "This array is used to update the price and/or quantity for one to four items in fixed price listings. For each item identified in the array, either the price, the quantity, or both fields must be included. These items can all be separate SKUs in the same multiple-SKU listing, items in four different listings, or a combination of the two."


class BulkUpdateItemCommitmentTagsInput(BaseModel):
    """This type is used to add or delete an item commitment tag for up to 100 item commitments."""

    item_commitment_tag_updates: list["UpdateItemCommitmentTagInput"] = Field(
        alias="itemCommitmentTagUpdates"
    )
    "This array is used to add or delete an item commitment tag for up to 100 item commitments.\n\n**Maximum number of item commitments**: 100"


class BulkUpdateOrderTagsInput(BaseModel):
    """The base request type for the **bulkUpdateOrderTags** mutation is used to update order tags."""

    updates: list["UpdateOrderTagInput"]
    "This array is used to provide updates to one or more order tags."


class BulkUpdatePurchaseQuotesInput(BaseModel):
    """The base input type used for the **bulkUpdatePurchaseQuotes** mutation."""

    updates: list["UpdatePurchaseQuoteInput"]
    "This array is used to provide updates on up to 100 purchase quotes.\n\n**Note**: A separate node is required for each purchase quote being updated."


class BuyerNegotiationHistoryInput(BaseModel):
    """The base request type for the **buyerNegotiationHistory** query. This type is used to define the filters for the response payload."""

    filters: Optional["NegotiationHistoryFilters"] = None
    "This object can be used to specify the filters used for retrieving a buyer's negotiation history. If This object is omitted, the following default filters will be used:\n- Time window: last **90 days** by most-recent activity\n- Recent negotiation status: **ACTIONABLE**\n- Initiator: **BUYER**"


class CommitToPurchaseInput(BaseModel):
    """The base request type for the **commitToPurchase** mutation. This type is used to define the information needed for creating a commitment for a listing. This includes the item ID of the item the buyer wishes to purchase, as well as the price and quantity of the item. Additional information, such as user consent and adult verification, may also be required as applicable."""

    item_id: str = Field(alias="itemId")
    "The unique identifier of the item the buyer wishes to purchase. If the item is part of a multi-SKU listing, the identifier of the variation is required."
    price: "AmountInput"
    "The Buy It Now price of the item the buyer wishes to purchase. The item commitment will only be created if the item's price matches this value at the time of processing. If the item's price has changed, or this value does not match the Buy It Now price of the item, an error will be returned and the item commitment will not be created."
    quantity: Optional[int] = 1
    "The number of units requested by the buyer. This value can not exceed the available quantity of the listing.\n\n**Default**: 1"
    user_consent_received: Optional[bool] = Field(
        alias="userConsentReceived", default=False
    )
    "This boolean specifies if the buyer gives their consent to buy an item. This field is required if the item is in a category that requires user consent. If `true`, this boolean confirms that the buyer has read and agrees to eBay's privacy policy. If this field is `false` and the item category requires user consent, an error will occur.\n\n**Default**: false"
    user_verified_as_adult: Optional[bool] = Field(
        alias="userVerifiedAsAdult", default=False
    )
    "This boolean specifies if the buyer can bid on adult-only items. This field is required if the item is in a category that requires adult verification. If `true`, this field confirms that the buyer has been verified as an adult. If this field is `false` and the item category requires adult verification, an error will occur.\n\n**Default**: false"


class ContractCancellationFilterInput(BaseModel):
    """This input type represents filters to narrow the set of contract cancellations returned.

    **Note**: All filters are combined with logical AND."""

    created_between: Optional["DateTimeRangeInput"] = Field(
        alias="createdBetween", default=None
    )
    "Filter by creation date range.\n\n**Default**: last 30 days"
    statuses: Optional[list[ContractCancellationStatusFilterPreset]] = Field(
        default_factory=lambda: [
            ContractCancellationStatusFilterPreset.AWAITING_ACTION_FROM_SELLER
        ]
    )
    "Filter by contract cancellation status types.\n\n**Default**: `[AWAITING_ACTION_FROM_SELLER]`, to highlight open cancellations"


class ContractCancellationInitialPageInput(BaseModel):
    """This input type provides filtering and sorting parameters for the first page of a contract cancellations query.

    **Note**: The same filters and sort order are also used when returning subsequent pages using cursor-based pagination."""

    filter_: "ContractCancellationFilterInput" = Field(alias="filter")
    "This object specifies filtering options for contract cancellations.\n\n**Default**: Returns all requested cancellations created in the last 30 days"
    sort: "ContractCancellationSortInput"
    "This object specifies sorting options for contract cancellations. Ascending sorts by `REQUEST_DATE` from oldest to newest.\n\n**Default**: sort by `REQUEST_DATE` in ascending order"


class ContractCancellationInput(BaseModel):
    """This input type defines the payload for the **contractCancellation** query, which is used to retrieve information about a contract cancellation."""

    cancellation_id: str = Field(alias="cancellationId")
    "The unique identifier of the contract cancellation to be retrieved."


class ContractCancellationSortInput(BaseModel):
    """This input type is used to define the filter and sort direction for contract cancellations."""

    sort_field: Optional[ContractCancellationSortField] = Field(
        alias="sortField", default=ContractCancellationSortField.REQUESTED_AT
    )
    "Specifies the field by which the contract cancellations are sorted.\n\n**Default**: Sorts by the requested date"
    sort_order: Optional[SortOrder] = Field(alias="sortOrder", default=SortOrder.ASC)
    "Specifies the sort direction of the contract cancellations returned in the result.\n\n**Default**: `ASC`"


class CounterOfferInput(BaseModel):
    """The base request type for the **counterOffer** mutation. This type defines the input information needed to respond to an active offer with different terms. This includes the item ID and offer ID associated with the offer the buyer wishes to counter, as well as the price and quantity of the counteroffer. An optional message can also be attached to the counteroffer to help explain or justify it."""

    item_id: str = Field(alias="itemId")
    "The unique identifier of the purchasable item for which the counteroffer is being made."
    message: Optional[str] = None
    "An optional message that can be used to explain or justify the counteroffer. This message will be visible to the seller and can help provide context for the proposed price or terms.\n\n**Maximum length**: 250 characters"
    offer_id: str = Field(alias="offerId")
    "The unique identifier of the existing offer being countered. The offer must have the 'PENDING' status and the user must be authorized to counter it."
    proposed_price: "AmountInput" = Field(alias="proposedPrice")
    "The price of the counteroffer for the item. This value must be greater than zero and in the item's listing currency.\n\n**Note**: If the **quantity** of the item is greater than '1', this value represents the price of one unit, not the entire order."
    quantity: Optional[int] = 1
    "The number of items being requested in the counteroffer. This value can not exceed the available quantity of the listing."


class CreateItemCommitmentCancellationInput(BaseModel):
    """This input type defines the payload for the **createItemCommitmentCancellation** mutation, identifying the item commitment to cancel, providing a reason, and whether to relist."""

    contract_cancellation_reason: ContractCancellationSellerReasonInput = Field(
        alias="contractCancellationReason"
    )
    "An enumerated value that indicates the reason for canceling the commitment (for example, `OUT_OF_STOCK` or `BUYER_REQUESTED`)."
    item_commitment_id: str = Field(alias="itemCommitmentId")
    "The unique identifier of the item commitment to be cancelled."
    relist_item: bool = Field(alias="relistItem", default=False)
    "This boolean field is used to indicate whether or not the line item(s) in the cancellation request should be relisted.\n\n**Note**: The value of this field must be `false` if the **contractCancellationReason** is `OUT_OF_STOCK`.\n\n**Default**: `false`"


class CreateListingAuctionPriceInput(BaseModel):
    """This type is used to provide auction-specific price settings for auction listings. Not applicable for multiple-SKU listings."""

    reserve_price: Optional[str] = Field(alias="reservePrice", default=None)
    "This field is used to set the lowest price at which the seller is willing to sell an auction listing. A small fee is charged to use this feature. If the **reservePrice** field value is not met or surpassed during bidding, the auction will end without a winning bidder. This price must be higher than the **startingBidPrice**. The price will be in the default currency for the marketplace for this listing. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."
    starting_bid_price: str = Field(alias="startingBidPrice")
    "This field is required for auction listings and sets the starting bid amount. The first bid must meet or exceed this value or it will be rejected. The price will be in the default currency for the marketplace for this listing. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."


class CreateListingBestOfferTermsInput(BaseModel):
    """This type is used if the seller wishes to make the Best Offer feature available for a fixed price or auction listing. Optionally, 'auto accept' and/or 'auto decline' price thresholds can be set up so a Best Offer can be automatically accepted or declined based on the value of the Best Offer."""

    auto_accept_threshold: Optional[str] = Field(
        alias="autoAcceptThreshold", default=None
    )
    "Include this field and set its value to a price at which Best Offers will be automatically accepted by the seller if they meet or exceed the price. For this field to have an effect, the listing category must support the Best Offer auto-accept feature and the corresponding **bestOfferEnabled** field must be included and set to `true`."
    auto_decline_threshold: Optional[str] = Field(
        alias="autoDeclineThreshold", default=None
    )
    "Include this field and set its value to a price at which Best Offers will be automatically declined by the seller if the price is at or below this value. For this field to have an effect, the listing category must support the Best Offer auto-decline feature and the corresponding **bestOfferEnabled** field must be included and set to true."
    best_offer_enabled: Optional[bool] = Field(alias="bestOfferEnabled", default=False)
    "This field enables or disables the Best Offer feature for a fixed-price or auction listing. If set to `true`, the Best Offer feature is enabled, allowing potential buyers to make offers on the item. If set to `false`, or omitted, the Best Offer feature is disabled.\n\n**Note**: For auction listings, the Buy It Now and Best Offer features cannot be used simultaneously.\n\n**Note**: If Best Offer is enabled for an auction listing, it is automatically disabled as soon as the listing receives a qualifying bid, and any pending offers or counteroffers are invalidated.\n\n**Default**: false"


class CreateListingBusinessEntityAddressInput(BaseModel):
    """This type is used to define the street address for a business entity such as the product manufacturer or responsible person."""

    address_line_1: str = Field(alias="addressLine1")
    "This field sets the first line of the entity's street address.\n\n**Maximum length**: 180 characters"
    address_line_2: Optional[str] = Field(alias="addressLine2", default=None)
    "This field sets the second line of the entity's street address. This field is not always used, but can be used for secondary address information such as 'Suite Number' or 'Apt Number'.\n\n**Maximum length**: 180 characters"
    city: str
    "This field sets the city of the entity's street address.\n\n**Maximum length**: 64 characters"
    country: CountryAlpha2Code
    "This field sets the two-letter ISO 3166-1 standard abbreviation of the country of the entity's address."
    postal_code: str = Field(alias="postalCode")
    "This field sets the postal code of the entity's street address.\n\n**Maximum length**: 9 characters"
    state_or_province: Optional[str] = Field(alias="stateOrProvince", default=None)
    "This field sets the state or province of the entity's street address.\n\n**Maximum length**: 64 characters"


class CreateListingBusinessEntityContactInput(BaseModel):
    """This type is used to provide contact information for a product manufacturer or responsible person. At least one of the three fields in this type must be specified for a product manufacturer or responsible person."""

    contact_url: Optional[str] = Field(alias="contactUrl", default=None)
    "This field is used to specify the entity's URL for their online Contact Us/Support page.\n\n**Maximum length**: 250 characters"
    email: Optional[str] = None
    "This field is used to specify the entity's email address.\n\n**Maximum length**: 180 characters"
    phone: Optional[str] = None
    "This field is used to specify the entity's phone number.\n\n**Maximum length**: 64 characters"


class CreateListingBuyerRestrictionsInput(BaseModel):
    """This type is used to block/disable a seller's account-level buyer restrictions and/or set a quantity limit per buyer threshold for a multiple-quantity, fixed price listing."""

    disable_buyer_restrictions: Optional[bool] = Field(
        alias="disableBuyerRestrictions", default=False
    )
    "This field can be included and set to `true` if the seller wishes to disable all buyer restrictions (that are set in the seller's account) for the listing.\n\n**Default**: false"
    quantity_limit_per_buyer: Optional[int] = Field(
        alias="quantityLimitPerBuyer", default=None
    )
    "This field is used to set the maximum quantity of items that a single buyer may purchase during the duration of a fixed price listing (single or multiple-SKU). The buyer is blocked from the purchase if that buyer is attempting to purchase a quantity of items that will exceed this value. Previous purchases made by the buyer are taken into account. For example, if **quantityLimitPerBuyer** is set to `5` for a listing, and *Buyer1* purchases a quantity of three in a previous sale, *Buyer1* is only allowed to purchase an additional quantity of two in subsequent orders on the same listing."


class CreateListingCharityInput(BaseModel):
    """This type is used if the seller wishes to donate a set percentage of each sale on the listing to a non-profit organization that is registered to receive donations on eBay's platform.

    **Note**: **eBay for Charity** is only supported on the eBay US, eBay UK, eBay Germany, and eBay Canada marketplaces."""

    charity_organization_id: str = Field(alias="charityOrganizationId")
    "The unique identifier of the non-profit organization that will benefit from the sale of the item. The [Charity API](https://developer.ebay.com/api-docs/commerce/charity/resources/methods) can be used to retrieve the numeric identifiers for the charities and to find out more about the organization."
    donation_percentage: int = Field(alias="donationPercentage")
    "This field sets the percentage of the purchase price that the seller chooses to donate to the selected non-profit organization for each sale generated by the listing. An integer value is used here with supported values ranging from 10 to 100. Within this range, only increments of 5 can be used, so 15, 20, 25, etc.\n\n**Minimum value**: 10\n\n**Maximum value**: 100"


class CreateListingCountryPolicyInput(BaseModel):
    """This type is used to specify one or more country-specific product compliance or takeback policies. Up to 6 product compliance policies may be set per country, but only 1 takeback policy may be set per country."""

    country: CountryAlpha2Code
    "The two-letter ISO 3166-1 standard abbreviation for a country that hosts an eBay marketplace, a marketplace to which the corresponding policy or policies apply. The supported values are `GB`, `DE`, `FR`, `IT`, and `ES`."
    policy_ids: list[str] = Field(alias="policyIds")
    "This array is used to set one or more country-specific product compliance policy ID values or one takeback policy ID value that will apply to the corresponding country. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used to retrieve all policies defined for a seller's account."


class CreateListingCustomPoliciesInput(BaseModel):
    """This type is used to specify global or country-specific product compliance and/or takeback policies for a listing."""

    product_compliance_policy_ids: Optional[list[str]] = Field(
        alias="productCompliancePolicyIds", default=None
    )
    "This array is used to specify one or more global product compliance policies that will be used for the listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all product compliance policies defined for a seller's account. The product compliance policies set with this array will apply to all countries where the seller operates. Product compliance policies provide buyers with important information and disclosures about products. Country-specific policies should be set with the **regionalProductCompliancePolicies** object instead.\n\n**Note**: The maximum number of product compliance policies allowed per listing is 6."
    regional_product_compliance_policies: Optional[
        "CreateListingRegionalProductCompliancePoliciesInput"
    ] = Field(alias="regionalProductCompliancePolicies", default=None)
    "This object is used specify one or more country-specific product compliance policies that will be used for the listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all product compliance policies defined for a seller's account. Product compliance policies provide buyers with important information and disclosures about products. Country-specific policies may be needed where countries might have special legal/regulatory requirements. For example, if you sell batteries in a country requiring disclosures that apply only to that country, a country-specific product compliance policy could contain this information. If country-specific policies are not needed, use the **productCompliancePolicyIds** array instead.\n\n**Maximum number of product compliance policies allowed per marketplace**: 6 (with supported countries being GB, DE, FR, IT, and ES)\n\n**Maximum number of product compliance policies allowed per listing**: 30 (6 per country)"
    regional_takeback_policies: Optional[
        "CreateListingRegionalTakebackPoliciesInput"
    ] = Field(alias="regionalTakebackPolicies", default=None)
    "This object is used to specify one or more country-specific takeback policies that will be used for a listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all takeback policies defined for a seller's account. The law in some countries may require sellers to take back a used product when the buyer buys a new product but wishes to dispose of it. Each country may only have one specific takeback policy. If a country-specific takeback policy is not needed, one global takeback policy is set with the **takebackPolicyId** field.\n\n**Maximum number of takeback policies allowed per marketplace**: 1 (with supported countries being GB, DE, FR, IT, and ES)\n\n**Maximum number of takeback policies allowed per listing**: 5 (1 per country)"
    takeback_policy_id: Optional[str] = Field(alias="takebackPolicyId", default=None)
    "This field is used to set the global takeback policy to use for the listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all takeback policies defined for a seller's account. The takeback policy set with this field will apply to all countries where the seller operates. Country-specific policies should be set with **regionalTakebackPolicies** object instead.\n\n**Maximum length of takeback policy ID**: 15 characters"


class CreateListingEnergyEfficiencyLabelInput(BaseModel):
    """This type is used to provide Energy Efficiency Label related information for such categories as appliances, smart phones, and tablets. Note that these three category types will also need Rating and Range product aspects. See the [Energy efficiency information](https://developer.ebay.com/api-docs/sell/static/inventory/energy-efficiency.html) topic for more information."""

    image_description: Optional[str] = Field(alias="imageDescription", default=None)
    "This field is used to provide a brief text-based summary of the information included on the Energy Efficiency Label for a product. The description should be concise and informative, providing key details about the energy efficiency of the product. If you provide `imageDescription`, then you need to provide `imageUrl`.\n\n**Maximum length**: 280 characters"
    image_url: Optional[str] = Field(alias="imageUrl", default=None)
    "This field is used to specify the URL to the Energy Efficiency Label image that is applicable to a product. This field is required if an Energy Efficiency Label is provided, and the URL provided must be an eBay Picture Services (EPS) URL using 'https'. The image resource of the **Media API** can be used to upload images to eBay.\n\n**Maximum length**: 200 characters"
    product_information_sheet_url: Optional[str] = Field(
        alias="productInformationSheetUrl", default=None
    )
    "The URL to the Product Information Sheet image that is applicable to a product. This field is required if an Energy Efficiency Label is provided, and the URL provided must be an eBay Picture Services (EPS) URL using 'https'. The image resource of the **Media API** can be used to upload images to eBay.\n\n**Maximum length**: 200 characters"


class CreateListingExtendedProducerResponsibilityInput(BaseModel):
    """This type is used to specify an eco-participation fee for item(s) in a listing. An eco-participation fee is a mandatory charge designed to fund the recycling and proper disposal of certain products at the end of their lifecycle. Eco-participation fees are one part of the Extended Producer Responsibility regulation enforced in EU countries."""

    eco_participation_fee: str = Field(alias="ecoParticipationFee")
    "This is the fee paid for new items to the eco-organization (for example, *eco-organisme* in France). It is a contribution to the financing of the disposal of the item responsibly. In a multiple-SKU listing, this fee should be specified at the variation level and not in this field. The [getExtendedProducerResponsibilityPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getExtendedProducerResponsibilityPolicies) method can be used to see if a leaf category supports, requires, or recommends eco-participation fees at the listing or variation level."


class CreateListingFulfillmentTermsInput(BaseModel):
    """This type is used to provide details on how the item will be delivered to the buyer. The data in this type includes available shipping services, ship-to and excluded shipping locations, shipping costs, package details, and more."""

    digital_delivery_supported: Optional[bool] = Field(
        alias="digitalDeliverySupported", default=False
    )
    "This field should be included and set to `true` if the item is a digital item that can be downloaded via a link or delivered to the buyer via email. The  [getListingTypePolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getListingTypePolicies) method can be used to see if a leaf category supports digital delivery.\n\n**Default**: false"
    global_shipping_supported: Optional[bool] = Field(
        alias="globalShippingSupported", default=False
    )
    "This field is deprecated along with eBay's Global Shipping Program (GSP) and should not be used. The eBay International Shipping (eIS) program has replaced GSP as eBay's intermediated international shipping program. eIS is an account-level setting that is available to eligible sellers on the eBay US, UK, Germany, and Canada marketplaces. If the seller's account is opted into this feature, no boolean flag needs to be set in the listing or in the shipping business policy. eIS will automatically be a shipping option if that seller ships internationally.\n\n**Default**: false"
    package_specifications: Optional[
        "CreateListingShippingPackageSpecificationsInput"
    ] = Field(alias="packageSpecifications", default=None)
    "This object is used to provide information about the shipping package that will be used to ship the item, and includes package type, weight, and dimensions. Package weight is required when calculated shipping is used, and shipping services generally have dimension and weight restrictions."
    shipping_terms: Optional["CreateListingShippingTermsInput"] = Field(
        alias="shippingTerms", default=None
    )
    "This object is used to provide information about where the item can be shipped, the shipping cost type, the shipping services offered, the handling time, applicable shipping discounts, and more."


class CreateListingGlobalProductIdentifiersInput(BaseModel):
    """This type is used to provide a Global Trade Item Number (GTIN) for the item. GTIN is a globally unique identifier for trade items used by companies to identify products. GTINs include UPCs, EANs, and ISBNs. Optionally, eBay will search for a catalog product against a provided GTIN if the **includeEbayProductDetails** field is included and set to `true`. If a matching eBay catalog product is found, the listing will automatically pick up product details of that catalog product, including product title, product description, product aspects, and stock photo(s)."""

    ean: Optional[str] = None
    "This field is used to supply a European Article Number (EAN) for a product. It is a 13-digit barcode standard used internationally for retail product identification. Also known as International Article Number. Some leaf categories may require an EAN, and you can use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see if a leaf category supports or requires this GTIN type. If you wish to search for an eBay catalog product based on this EAN, include the **includeEbayProductDetails** field and set its value to true."
    isbn: Optional[str] = None
    "This field is used to supply an International Standard Book Number (ISBN) for a product. It is a unique identifier for books and book-like products. Can be 10 digits (older format) or 13 digits (current format). Some leaf categories may require an ISBN, and you can use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see if a leaf category supports or requires this GTIN type. If you wish to search for an eBay catalog product based on this ISBN, include the **includeEbayProductDetails** field and set its value to true.\n\n**Maximum length**: 13 characters"
    upc: Optional[str] = None
    "This field is used to supply a Universal Product Code (UPC) for a product. It is a 12-digit barcode standard used primarily in North America for retail product identification. Some leaf categories may require a UPC, and you can use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see if a leaf category supports or requires this GTIN type. If you wish to search for an eBay catalog product based on this UPC, include the **includeEbayProductDetails** field and set its value to `true`.\n\n**Maximum length**: 12 characters"


class CreateListingHazardousMaterialInput(BaseModel):
    """This type is used to provide hazardous material related information about a product, including pictograms and statements. The [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method can be used to see which leaf categories require or recommend hazardous material information."""

    additional_information: Optional[str] = Field(
        alias="additionalInformation", default=None
    )
    "This field is used by the seller to provide component information for the listing. For example, component information can provide the specific material of Hazmat concern.\n\n**Maximum length**: 120 characters"
    pictogram_codes: Optional[list[str]] = Field(alias="pictogramCodes", default=None)
    "This array is used to specify one to four pictogram codes that represent the possible hazard(s) that a product poses. The pictograms that are stated on the product's Safety Data Sheet should be used. Use the [getHazardousMaterialsLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getHazardousMaterialsLabels) method to retrieve the codes that can be passed into this array. The pictogram(s) that the code(s) represent will be painted on the created listing.\n\n**Maximum number of pictogram codes allowed**: 4 pictograms\n\n**Maximum length of each pictogram code**: 15 characters"
    signal_word_code: Optional[str] = Field(alias="signalWordCode", default=None)
    "This field is used to set the hazardous material signal word for the product. Use the [getHazardousMaterialsLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getHazardousMaterialsLabels) method to retrieve the strings that can be passed into this array.\n\n**Maximum length**: 15 characters"
    statement_codes: list[str] = Field(alias="statementCodes")
    "This array is used to specify one to eight hazardous statement codes that are applicable to the product. These codes map to actual hazardous statement text. Use the [getHazardousMaterialsLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getHazardousMaterialsLabels) method to retrieve the statement codes that can be passed into this array. The hazardous statements that the code(s) represent will be painted on the created listing.\n\n**Maximum of statement codes allowed**: 8 statements\n\n**Maximum length of each statement code**: 15 characters"


class CreateListingInput(BaseModel):
    """The base request type for the **createListing** mutation. This type is used to provide product details, eBay marketplace, listing terms, and price and quantity information for each item available for sale in the listing. For multiple-SKU listings, the **listingVariations** type must also be included to define the common aspects of the multiple-SKU listing and unique variations that are available through that multiple-variation listing."""

    idempotency_key: str = Field(alias="idempotencyKey")
    "This field allows the user to provide a client-side idempotency key to help avoid duplicate listings when a **createListing** mutation is retried after a system failure. It must be 32 characters long, contain only hexadecimal characters (0–9 and A–F), and be unique for the seller across all eBay marketplaces."
    inventory_tracking_by_sku: Optional[bool] = Field(
        alias="inventoryTrackingBySku", default=True
    )
    "This boolean indicates whether the listing is tracked by SKU.\n- If `true`, the SKU is used for inventory tracking and can be used in place of the eBay Item ID in other API calls that support SKU as an input field. The SKU must be unique across active listings and cannot be reused until the existing listing has ended.\n- If `false`, the listing is tracked by eBay Item ID, even when a SKU is provided. This allows the same SKU to be used for multiple listings.\n**Default**: true"
    listing_items: "CreateListingItemsInput" = Field(alias="listingItems")
    "An array of one or more purchasable items. A single-SKU listing will only have one item object, while a multiple-SKU listing will have numerous item objects. Each item object will have price, quantity, and global product identifiers if applicable. Item objects within multiple-SKU listings will show unique traits that differentiate them from the rest of the variations within the listing.\n\n**Note**: A SKU value is optional for a single-variation listing, but mandatory for a multiple-SKU listing.\n\n**Maximum number of items for a multi-SKU listing**: 250"
    listing_terms: "CreateListingTermsInput" = Field(alias="listingTerms")
    "This object is used to provide listing terms details for the listing, including listing format, listing duration, payment terms, return policy, fulfillment terms, and more."
    listing_variations: Optional["CreateListingVariationsInput"] = Field(
        alias="listingVariations", default=None
    )
    "This object is required for multiple-SKU listings and not applicable to single-SKU listings. This object provides details on the available product variations within the listing, and which traits are different for each of these variations. Products in a multiple-variation listing tend to vary by one or more traits such as color and size, and interested buyers need to select which variation they want to purchase. For example, the `Blue, Large` t-shirt.\n\n**Maximum number of variations per multiple-SKU listing**: 250"
    marketplace: ListingMarketplace
    "This field is used to identify the eBay marketplace where the listing will be created. See [`ListingMarketplace`] for list of supported enumeration values. It determines the regional settings, currency, and other marketplace-specific configurations."
    options: Optional["ListingOptionsInput"] = None
    "This object allows a user to run a **createListing** mutation in validation mode, which means that the listing object will be validated, but a successful mutation will not create a listing."
    product: "CreateListingProductInput"
    "This object is used to provide product data for the listing. Product data under this object includes title, description, product aspects, item condition, images, and more."
    sku: Optional[str] = None
    "This field is for the seller-defined Stock Keeping Unit (SKU) that identifies the entire listing. Providing a SKU at any level (listing or item) enables the listing to be tracked and managed by SKU.\n\nFor **single-SKU listings**, this field provides the definitive SKU for the listing. If this field is omitted, the SKU provided on the single item within the `items` list can be used instead to identify the listing.\n\nFor **multiple-SKU listings**, this field acts as an optional, overall identifier for the group of variations. Each individual variation must still have its own unique SKU.\n\n**Maximum length**: 50 characters"


class CreateListingItemAvailabilityInput(BaseModel):
    """This type is used to provide the available quantity for a purchasable item."""

    quantity_available: int = Field(alias="quantityAvailable")
    "The quantity available for an item. For auction listings, this value must always be 1. For a multiple-SKU listing, each item variation can have its own quantity value, allowing sellers to manage inventory for each variation independently.\n\n**Note**: For a multiple-SKU listing, the quantity for an item variation can be be set to 0 if the SKU is temporarily out of stock, but a seller wishes to retain the variation and restock inventory at a later time."


class CreateListingItemCompatibilitiesInput(BaseModel):
    """This type is used to define motor vehicles or assemblies that are compatible with a **Parts & Accessories** item. This structured compatibility information helps buyers filter and find parts that are compatible with their specific vehicles."""

    item_compatibilities: Optional[list["CreateListingItemCompatibilityInput"]] = Field(
        alias="itemCompatibilities", default=None
    )
    "This array is used to define a set of compatible vehicles or assemblies through a set of name-value pairs such as *Year*, *Make*, and *Model*. The required/applicable names and values are specific to the primary category for the listing, and can be found using the [getCompatibilityPropertyNames](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyNames) and [getCompatibilityPropertyValues](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyValues) methods of the **Metadata API**.\n\n**Maximum number of allowed compatibilities on the listing**: 3000"


class CreateListingItemCompatibilityInput(BaseModel):
    """This type is used to define motor vehicles or assemblies that are compatible with a **Parts & Accessories** item. This structured compatibility information helps buyers filter and find parts that are compatible with their specific vehicles."""

    compatibilities: list["NameValuesPairInput"]
    "This array is used to define a set of compatible vehicles or assemblies through a set of name-value pairs such as *Year*, *Make*, and *Model*. The required/applicable names and values are specific to the primary category for the listing, and can be found using the [getCompatibilityPropertyNames](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyNames) and [getCompatibilityPropertyValues](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyValues) methods of the **Metadata API**.\n\n**Maximum number of allowed compatibilities on the listing**: 3000\n\n**Maximum compatibility name length**: 65\n\n**Maximum compatibility value length**: 65"
    compatibility_notes: Optional[str] = Field(alias="compatibilityNotes", default=None)
    "The seller may optionally enter any notes pertaining to the parts compatibility being specified. For example, if this Compatibility information applies to a vehicle, a seller may use this field to specify the placement of the part on a vehicle or the type of vehicle a part fits.\n\n**Maximum length**: 500 characters"


class CreateListingItemConditionDescriptorInput(BaseModel):
    """This type is used to provide more item condition information through name-value pairs about single graded and ungraded trading cards in the following categories: *Non-Sport Trading Card Singles (183050)*, *CCG Individual Cards (183454)*, and *Sports Trading Card Singles (261328)*. Graded cards require the **Grader** and the **Grade** descriptors, while ungraded cards require a **Card Condition** descriptor unique to trading cards, such as `Near mint or better`."""

    additional_information: Optional[str] = Field(
        alias="additionalInformation", default=None
    )
    "This field can be used to provide additional information about a condition descriptor. One example is using this field to specify the **Certification Number** for a graded card.\n\n**Maximum length**: 30 characters"
    name: Optional[str] = None
    "This field is used to pass in the alphanumeric identifier of the condition descriptor that maps to the condition descriptor name. The IDs for condition descriptor names can be found by using the [getItemConditionPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getItemConditionPolicies) method of the **Metadata API**, passing in the category ID as a filter query parameter. Condition descriptor names for graded cards include **Grader** and **Grade** (both required) and **Certification Number** (optional), and condition descriptor names for ungraded cards include **Card Condition**."
    values: Optional[list[str]] = None
    "This array is used to pass in the alphanumeric identifier of the condition descriptor value that maps to an actual value supported by the condition descriptor. For example, graded cards require **Grader** and **Grade** as condition descriptor names, so the value(s) in this array will show the organization that graded the card and the card's actual grade, which ranges from 1 to 10. The numeric IDs for condition descriptor values can be found by using the [getItemConditionPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getItemConditionPolicies) method of the **Metadata API**, passing in the category ID as a filter query parameter. Locate the Condition descriptor name first in the response, and then look for the corresponding values in the **conditionDescriptorValues** array of that response."


class CreateListingItemConditionInput(BaseModel):
    """This type is used to express the condition of an item. A large majority of eBay categories require a condition, and this condition is specified through a numeric identifier in the **conditionId** field. For non-new items, it is highly recommended that the **conditionDescription** field be used to provide specific details about the item's condition or 'wear and tear'. The **conditionDescriptor** array is used to provide condition details of graded and ungraded trading cards in a structured manner."""

    condition_description: Optional[str] = Field(
        alias="conditionDescription", default=None
    )
    "This field is used to provide additional details about a non-new item's physical state, including any defects, wear, or other characteristics that affect its condition. This field can be used for all categories except those that require the **conditionDescriptors** array.\n\n**Maximum length**: 1000 characters"
    condition_descriptors: Optional[
        list["CreateListingItemConditionDescriptorInput"]
    ] = Field(alias="conditionDescriptors", default=None)
    "This array is used to provide more item condition information through name-value pairs about single graded and ungraded trading cards in the following categories: *Non-Sport Trading Card Singles (183050)*, *CCG Individual Cards (183454)*, and *Sports Trading Card Singles (261328)*. Graded cards require the **Grader** and the **Grade** descriptors, while ungraded cards require a **Card Condition** descriptor unique to trading cards, such as `Near mint or better`."
    condition_id: Optional[str] = Field(alias="conditionId", default=None)
    "This field is used to set the item's condition using the numeric identifier for a condition. Some common condition IDs include *1000 New* and *3000 Used*. Supported conditions and the text used to describe the conditions vary by marketplace and leaf category. Use the [getItemConditionPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getItemConditionPolicies) method to get the supported condition IDs and their descriptions for leaf categories."


class CreateListingItemInput(BaseModel):
    """This type is used to create a specific purchasable item within a listing. It includes a unique combination of identifying characteristics such as global identifiers, listing terms, availability, price, and regulatory information requirements. Every listing contains at least one item, providing a unified approach that works transparently across simple single-SKU listings and complex multiple-SKU listing."""

    item_terms: "CreateListingItemTermsInput" = Field(alias="itemTerms")
    "This object is used to specify the pricing information, available quantity, and eco-participation fee (if applicable) for a purchasable item. Each item should have price and quantity."
    product: Optional["CreateListingItemProductInput"] = None
    "For either a single-SKU or a multiple-SKU listing, this object can be used to provide a Global Trade Item Number (GTIN) for a product or an eBay product ID (ePID). If the ePID is found or if a provided GTIN value is matched to an eBay catalog product, the product details of that product definition will prefill the listing being created. For a multiple-SKU listing, the **traits** array is required and identifies the unique traits of the variation within that multiple-SKU listing. Common unique traits within a multiple-SKU listing are `Color` and `Size`. For example, a `Blue, Large` shirt. Each item in a multiple-SKU listing must have a unique combination of trait values."
    sku: Optional[str] = None
    "The seller-defined Stock-Keeping Unit (SKU) value uniquely identifies a purchasable item in the listing. Providing a SKU for any item ensures the entire listing can be managed by SKU. For single-SKU listings, this field acts as a fallback and its value is used only if a SKU is not provided at the top level (**CreateListingInput**) Otherwise, this field is ignored if provided. For multiple-SKU listings, however, this field is required and its value must be unique for each variation in the listing.\n\n**Maximum length**: 50 characters"


class CreateListingItemLocationInput(BaseModel):
    """This type is used to provide the item's physical location. Item location is required for every fixed price and auction listing. The **country** field is always required, and either the **postalCode** or **location** must also be provided, but not necessarily both."""

    country: CountryAlpha2Code
    "The two-letter country code, as defined in the ISO-3166 standard, must be specified in this field to indicate the country where the item is located. Please keep in mind that the item is often located in the same country as the listing marketplace, but this is not a requirement."
    location: Optional[str] = None
    "The field indicates the geographic location (city and state/province) where the listing is physically located. If you do not provide a value in this field, you must provide a value in the **postalCode** field and the field value will be derived from the postal code in the created listing.\nFor the CLASSIFIED_AD format for Motor vehicles, the value provided in the field is used as item location only if the **addressLine1** and **addressLine2** fields of the **CreateListingSellerContactInput** are not provided. If the **addressLine1** and **addressLine2* fields of the **CreateListingSellerContactInput** are provided, the item location field value is ignored.\n\n**Maximum length**: 200 characters"
    postal_code: Optional[str] = Field(alias="postalCode", default=None)
    "The postal code (zip code) where the listing is physically located. Either the **location** field or the **postalCode** field must be specified or an error will occur. Postal/zip code format varies by region. e.g. US: 5-digit numeric codes (e.g., 12345), Australia: 4-digit numeric codes (e.g., 2000), GB: Variable-length alphanumeric codes with letters and numbers (e.g., SW1A 1AA). Other regions follow local postal service standards.\n\n**Maximum length**: 32 characters"


class CreateListingItemPricingTermsInput(BaseModel):
    """This type is used to provide price data for an item in a listing, including the price for a fixed price listing or the 'Buy it Now' price for an auction listing. Other price fields include auction starting bid price, auction reserve price, and other settings related to discount pricing features."""

    auction_price: Optional["CreateListingAuctionPriceInput"] = Field(
        alias="auctionPrice", default=None
    )
    "This object is used to provide auction-specific price settings including starting bid price and reserve price."
    fixed_price: Optional[str] = Field(alias="fixedPrice", default=None)
    "This field sets the price of a fixed price item or the 'Buy it Now' price for an auction listing. This field is required for fixed price listings. The 'Buy it Now' option is disabled for an auction listing as soon as that listing has a qualifying bid. The price will be in the default currency for the marketplace for this listing. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."
    marketing_price: Optional["CreateListingMarketingPriceInput"] = Field(
        alias="marketingPrice", default=None
    )
    "This object is used to provide pricing and other settings related to the Minimum Advertised Price, Strikethrough Pricing, or eBay Outlet features. All three of these features are restricted and sellers must qualify to use them."


class CreateListingItemProductInput(BaseModel):
    """This type can be used to provide a Global Trade Item Number (GTIN) for a product or an eBay product ID (ePID). If the ePID is found or if a provided GTIN value is matched to an eBay catalog product, the product details of that product definition will prefill the listing being created. For a multiple-SKU listing, the **traits** array is required and identifies the unique traits of the variation within that multiple-SKU listing. Common unique traits within a multiple-SKU listing are `Color` and `Size`. For example, a `Blue, Large` shirt. Each item in a multiple-SKU listing must have a unique combination of trait values."""

    product_identifiers: Optional["CreateListingProductIdentifiersInput"] = Field(
        alias="productIdentifiers", default=None
    )
    "This object is used to provide a Global Trade Item Number (GTIN) or an eBay product ID (ePID) for a product. If an eBay catalog product is found that maps to a GTIN or an ePID, product details of that eBay catalog product will be used to populate the listing. The product details in a catalog product include product title, product description, aspects, eBay leaf category, and stock photo.\n\n**Note**: If an eBay catalog product is found and used to prefill a listing, any other product-related details provided by the seller may be dropped."
    traits: Optional[list["NameValuePairInput"]] = None
    "This array is required for multiple-SKU listings and is used to provide the traits that make each item unique in context of the multiple-SKU listing. Each item in a multiple-SKU listing must have a unique combination of trait values, and the trait names and trait values specified here must be defined as available trait names and trait values in the **variationDetails** object. An error will be thrown if the specified traits do not match the variation traits defined in the **variationDetails** object.\n\n**Note**: The traits must match the marketplace's language and locale.\n\n**Maximum allowed traits**: 5\n\n**Maximum length for trait names and values**: 65 characters"


class CreateListingItemsInput(BaseModel):
    """This type is used to provide an array of one or more purchasable items. A single-SKU listing will only have one item object, while a multiple-SKU listing will have numerous item objects. Each item object will have price, quantity, and global product identifiers if applicable. Item objects within multiple-SKU listings will show unique traits that differentiate them from the rest of the variations within the listing. Use the **items** field to provide the details for each product variation."""

    items: list["CreateListingItemInput"]
    'This array is used to define a list of purchasable items to be created for the listing. For a single-SKU listing, this array must contain exactly one item object. For a multiple-SKU listing, it must contain one item object for each product variation (e.g. one for "Red / Large", one for "Blue / Small").\n\n**Maximum number of items for a multiple-SKU listing**: 250.'


class CreateListingItemTermsInput(BaseModel):
    """This type is used to provide quantity and pricing information for a purchasable item. All SKUs within a multiple-SKU listing must have their own quantity and price values. All SKUs may have the same price, but prices also may vary by SKU. This type is also used to provide an eco-participation fee if applicable for the item."""

    availability: "CreateListingItemAvailabilityInput"
    "This object is used to provide the available quantity for a purchasable item. This field is required for all purchasable items."
    extended_producer_responsibility: Optional[
        "CreateListingExtendedProducerResponsibilityInput"
    ] = Field(alias="extendedProducerResponsibility", default=None)
    "This object is used to specify an eco-participation fee for an item. An eco-participation fee is a mandatory charge designed to fund the recycling and proper disposal of certain products at the end of their lifecycle. Eco-participation fees are one part of the Extended Producer Responsibility regulation enforced in EU countries."
    pricing_terms: "CreateListingItemPricingTermsInput" = Field(alias="pricingTerms")
    "This object is used to provide price data for the item, including the price for a fixed price item or the *Buy it Now* price for an auction item. Other price fields include auction starting bid price, auction reserve price, and other settings related to discount pricing features.\n\n**Note**: Each item within a multiple-SKU listing can have its own price, allowing for different pricing based on traits (e.g., larger sizes might cost more than smaller ones)."


class CreateListingLifecycleTermsInput(BaseModel):
    """This type is used to set the duration of the listing, and can also be used to set a future date when the listing will become active."""

    listing_duration_in_days: ListingDurationInDays = Field(
        alias="listingDurationInDays"
    )
    "This field indicates the time duration of the listing. All fixed price listings must be set to `GTC`(Good 'til Cancelled), but the listing duration days of auction and ad listings may vary based on marketplace and category. The [getListingTypePolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getListingTypePolicies) method can be used to see supported durations for each leaf category."
    scheduled_to_start_at: Optional[str] = Field(
        alias="scheduledToStartAt", default=None
    )
    "This field is used if the user wishes to have the eBay listing go live at a later date/time and not immediately upon creating the listing. The timestamp specified in this field must be a future date. For more information on eBay scheduled listings, see the [Listing durations and timings](https://www.ebay.com/help/selling/listings/creating-managing-listings/selecting-listing-duration?id=4652) help topic."


class CreateListingLocalDistanceInput(BaseModel):
    """This type is used to define the radius for a local listing, making it available to buyers within that specified area. The seller's supplied **postalCode** or **location** field value will be used as the center point for this radius."""

    distance: int
    "The numeric value for the radius. The unit of measurement for this value is specified in the **distanceUnit** field. This value defines the radius of the area around the seller's location where the listing will be visible to local buyers. The user can call the [getMotorsListingPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getMotorsListingPolicies) method of the **Metadata API** to get supported distances. Look for the [localListingDistances](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getMotorsListingPolicies#response.motorsListingPolicies.localListingDistances) array in the response."
    distance_unit: DistanceUnit = Field(alias="distanceUnit")
    "The unit of measurement used for the **distance**. Currently, the only supported value is `MILES`."


class CreateListingManufacturerInput(BaseModel):
    """This type is used to provide the name and contact information for the manufacturer of the item. As a part of General Product Safety Regulation (GPSR) requirements, sellers operating in, or shipping to EU-based countries or Northern Ireland are conditionally required to provide product manufacturer information in their eBay listings."""

    address: Optional["CreateListingBusinessEntityAddressInput"] = None
    "The street address for the product manufacturer is provided in this object."
    company_name: str = Field(alias="companyName")
    "This field specifies the name of the company that manufactured the product. This field is required if manufacturer information is supplied.\n\n**Maximum length**: 100 characters"
    contact: Optional["CreateListingBusinessEntityContactInput"] = None
    "This object is used to provide the phone number, email address, and/or the Contact/Support page URL for the product manufacturer. At least one of the three is required if manufacturer information is supplied."


class CreateListingMarketingPriceInput(BaseModel):
    """This type provides pricing and other settings related to the Minimum Advertised Price, Strikethrough Pricing, or eBay Outlet features. All three of these features are restricted and sellers must qualify to use them."""

    made_for_outlet_comparison_price: Optional[str] = Field(
        alias="madeForOutletComparisonPrice", default=None
    )
    "This field is used to set and display the **Made for Outlet** comparison price for a listing, and can only be used if the listing will be displayed on an eBay Outlet page. This is a restricted feature that sellers must qualify to use. The price format must be according to the marketplace's currency format. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."
    minimum_advertised_price: Optional[str] = Field(
        alias="minimumAdvertisedPrice", default=None
    )
    "This field is used to set the Minimum Advertised Price (MAP) for a listing. MAP is an agreement between suppliers (or manufacturers (OEM)) and the retailers (sellers) stipulating the lowest price a listing is allowed to be advertised at. Sellers can offer prices below MAP by means of other discounts. This only applies to fixed price listings and auction listings with the 'Buy It Now' option. This is a restricted feature that sellers must qualify to use. The price format must be according to the marketplace's currency format. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."
    minimum_advertised_price_exposure: Optional[
        ListingMinimumAdvertisedPriceExposure
    ] = Field(
        alias="minimumAdvertisedPriceExposure",
        default=ListingMinimumAdvertisedPriceExposure.PRE_CHECKOUT,
    )
    "This field is only applicable for the Minimum Advertised Price feature, and controls whether the discounted price is shown to buyers prior to checkout by the buyer clicking on a link on the View Item page, or the discounted price is shown just prior to checkout when the buyer has clicked the Buy button. See the [ListingMinimumAdvertisedPriceExposure] enum type for the list of possible values.\n\n**Default**: PRE_CHECKOUT"
    original_retail_price: Optional[str] = Field(
        alias="originalRetailPrice", default=None
    )
    "This field must be provided if a qualified seller is using the Strikethrough Price feature. The 'originalRetailPrice' price is the actual retail price set by the manufacturer (OEM). The price specified in this field should always be more than the price specified in the **fixedPrice** field. The price format must be according to the marketplace's currency format. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."
    sold_off_ebay: Optional[bool] = Field(alias="soldOffEbay", default=False)
    "This field is only applicable for the Strikethrough Price feature, and is used to indicate whether or not the same item was being sold on another e-commerce site at the manufacturer suggested (OEM) retail price. If the Strikethrough Price feature is being used, either this field or the **soldOnEbay** field must be included and set to `true`, and it is acceptable for them both to be included and set to `true`. Set this field to `true` if the item was being sold on another e-commerce site at the manufacturer suggested (OEM) retail price.\n\n**Default**: false"
    sold_on_ebay: Optional[bool] = Field(alias="soldOnEbay", default=False)
    "This field is only applicable for the Strikethrough Price feature, and is used to indicate whether or not the same item was being sold on an eBay marketplace at the manufacturer suggested (OEM) retail price. If the Strikethrough Price feature is being used, either this field or the **soldOffEbay** field must be included and set to `true`, and it is acceptable for them both to be included and set to `true`. Set this field to `true` if the item was being sold on an eBay marketplace at the manufacturer suggested (OEM) retail price.\n\n**Default**: false"


class CreateListingMotorVehicleDepositInput(BaseModel):
    """This type is used when the seller requires a deposit to secure the purchase of a motor vehicle. The settings under this object include the amount of the deposit, when the deposit is due, and when the full payment of the motor vehicle is due."""

    days_to_make_full_payment: Optional[ListingTimeDuration] = Field(
        alias="daysToMakeFullPayment", default=None
    )
    "This field is used to set the due date (in days) for the buyer to pay off the full balance of the motor vehicle. The clock starts on the full payment due date as soon as the buyer commits to buying the vehicle by clicking the 'Buy It Now' button, by winning the auction, or by the seller accepting that buyer's Best Offer/counteroffer. The supported values here are `DAYS_3` `DAYS_7`, `DAYS_10`, and `DAYS_14`.\n\n**Default**: DAYS_7"
    deposit_amount: Optional[str] = Field(alias="depositAmount", default=None)
    "This field sets the required deposit amount to secure the purchase of a motor vehicle. This field is required if the seller is requiring a deposit. This deposit must be made immediately by the buyer if **immediatePay** is set to `true`, or within 24, 48, or 72 hours (set with **hoursToDeposit** field) if **immediatePay** is set to `false`.\n\n**Maximum value**: 2000 USD (non-immediate pay), 500 USD (immediate pay)"
    deposit_required: Optional[bool] = Field(alias="depositRequired", default=False)
    "This field is included and set to `true` if the seller requires a deposit to secure the purchase of a motor vehicle.\n\n**Default**: false"
    hours_to_deposit: Optional[int] = Field(alias="hoursToDeposit", default=None)
    "This field is used to set the deadline (in hours) for the motor vehicle deposit. The deposit amount is specified in the **depositAmount** field. The clock starts on the deposit deadline as soon as the buyer commits to buying the vehicle by clicking the 'Buy It Now' button, by winning the auction, or by the seller accepting that buyer's Best Offer/counteroffer. The three supported integer values here are 24, 48, and 72 (hours). If **immediatePay** is `true`, and the listing qualifies for immediate payment (e.g. the 'Buy It Now' button is used), this field will not be applicable, since the buyer will be required to pay any deposit amount immediately (and not within 24, 48, and 72 hours).\n\n**Default**: 48"


class CreateListingMotorVehicleIdentifierInput(BaseModel):
    """This type is needed for motor vehicle listings to provide the Vehicle Identification Number (VIN) or the Vehicle Registration Mark (VRM) for the motor vehicle."""

    vin: Optional[str] = None
    "The Vehicle Identifier Number (VIN) of the motor vehicle that is to be sold. The VIN or the VRM IDs are needed for motor vehicle listings.\n\n**Maximum length**: 17 characters"
    vrm: Optional[str] = None
    "The Vehicle Registration Mark (VRM) of the motor vehicle that is to be sold. The VIN or the VRM IDs are needed for motor vehicle listings."


class CreateListingOverrideShippingOptionInput(BaseModel):
    """This type is used to override the shipping costs for one or more domestic or international shipping service options defined in the fulfillment business policy being used for the listing. The shipping costs provided will only affect the listing and will not update the fulfillment business policy."""

    additional_unit_shipping_cost: Optional[str] = Field(
        alias="additionalUnitShippingCost", default=None
    )
    "This field is used to override the additional unit shipping cost set in the fulfillment business policy for the shipping service option identified through the corresponding **rank** field. The dollar value supplied here will be used when calculating the total shipping cost when a buyer is purchasing multiple quantities of the same line item. Note that this value should never be higher than the base shipping cost."
    international_shipping_option: Optional[bool] = Field(
        alias="internationalShippingOption", default=False
    )
    "This field is used to specify if the shipping service option identified through the corresponding **rank** field is a shipping service. The value of this field should be set to `false` if the shipping service is a domestic shipping service, and `true` if it is an international shipping service.\n\n**Default**: false"
    rank: int
    "The integer value specified here identifies the shipping service in the fulfillment business policy whose cost value(s) will be overridden. This should be a positive integer from 1 to 4 if overriding a domestic shipping service option or from 1 to 5 if overriding an international shipping service option. A rank value of `1` means it is the first shipping option displayed in the View Item page."
    shipping_cost: Optional[str] = Field(alias="shippingCost", default=None)
    "This field is used to override the shipping cost set in the fulfillment business policy for the shipping service option identified through the corresponding **rank** field. The dollar value supplied here will be used when calculating the total shipping cost for the line item."


class CreateListingPackageDimensionsInput(BaseModel):
    """This type is used to specify the dimensions of the shipping package according to the unit of measurement applicable to the marketplace. When specifying the dimensions of the shipping package, all three values (length, width, and height) are required. The precision of the dimension values is up to two decimal places."""

    height: float
    "The height (or depth) of the shipping package specified according to the unit of measurement applicable to the marketplace. For English measurement system, the supported unit of measurement is inches. For Metric measurement system, the supported unit of measurement is centimeters. The precision of the dimension values is up to two decimal places.\n\n**Minimum value**: 0.1\n\n**Maximum value**: As allowed by the selected shipping service"
    length: float
    "The length of the shipping package according to the unit of measurement applicable to the marketplace. For English measurement system, the supported unit of measurement is inches. For Metric measurement system, the supported unit of measurement is centimeters. The precision of the dimension values is up to two decimal places.\n\n**Minimum value**: 0.1\n\n**Maximum value**: As allowed by the selected shipping service"
    width: float
    "The width of the shipping package according to the unit of measurement applicable to the marketplace. For English measurement system, the supported unit of measurement is inches. For Metric measurement system, the supported unit of measurement is centimeters. The precision of the dimension values is up to two decimal places.\n\n**Minimum value**: 0.1\n\n**Maximum value**: As allowed by the selected shipping service"


class CreateListingPackageWeightInput(BaseModel):
    """This type is used to specify the weight of the shipping package according to the unit of measurement applicable to the marketplace. The weight of the shipping package is required when the listing is using the calculated shipping cost type. For English measurement system, the supported unit of measurement is pounds for **majorUnit** and ounces for **minorUnit**. For Metric measurement system, the supported unit of measurement is kilograms for **majorUnit** and grams for **minorUnit**.

    **Note**: When specifying the weight of the shipping package, at least one of the two values (major or minor) is required."""

    major_unit: Optional[int] = Field(alias="majorUnit", default=None)
    "The major weight value of the shipping package according to the unit of measurement applicable to the marketplace. The major weight value is the whole number part of the weight. For English measurement system, the supported unit of measurement for **majorUnit** is pounds. For Metric measurement system, the supported unit of measurement for **majorUnit** is kilograms.\n\n**Note**: If the package weighs less than one pound or one kilogram, *0* can be used as the value for this field.\n\n**Minimum value**: 0\n\n**Maximum value**: As allowed by the selected shipping service"
    minor_unit: Optional[int] = Field(alias="minorUnit", default=None)
    "The minor weight value of the shipping package according to the unit of measurement applicable to the marketplace. The minor weight value is the decimal part of the weight. For English measurement system, the supported unit of measurement for **minorUnit** is ounces. For Metric measurement system, the supported unit of measurement for **minorUnit** is grams.\n\n**Minimum value**: 0\n\n**Maximum value**: 15 for English measurement system (ounces); 999 for Metric measurement system (grams)"


class CreateListingPaymentTermsInput(BaseModel):
    """This type is used to provide various payment terms and information for the listing, including offline payment methods and motor vehicle deposit information. This type also has a **businessPolicyId** field that is used to associate a payment business policy with the listing."""

    business_policy_id: Optional[str] = Field(alias="businessPolicyId", default=None)
    "This field is used to specify a payment business policy to use for the listing. If this field is used, none of the other fields in this object should be used since all payment settings are configured in the business policy instead. The [getPaymentPolicies](https://developer.ebay.com/api-docs/sell/account/resources/payment_policy/methods/getPaymentPolicies) method can be used to retrieve all payment business policies defined for a seller on an eBay marketplace."
    immediate_pay: Optional[bool] = Field(alias="immediatePay", default=False)
    '**Deprecated**: Immediate payment is no longer a seller setting, and this field no longer controls payment routing. eBay now determines whether immediate payment is required for each transaction type. For example, standard fixed-price listings and Motors listings with a deposit route buyers directly to checkout, while valid Commit to Buy cases (such as Freight, or Motors listings without a deposit request) continue to route to Commit to Buy. Any value submitted in this field is ignored.\n\nIf this field is submitted, the call still succeeds, and a warning is returned in the **warnings** array with the warning code `LSTNG_IMMEDIATE_PAY_DEPRECATED` and the message "Immediate pay is deprecated. eBay automatically determines whether immediate payment is required, and any provided value is ignored." This field will be retired in a future release and applications should stop sending this field.\n\n**Note**: This field is not applicable if the seller is using business policies.\n\n**Default**: false'
    motor_vehicle_deposit: Optional["CreateListingMotorVehicleDepositInput"] = Field(
        alias="motorVehicleDeposit", default=None
    )
    "This object is used when the seller requires a deposit to secure the purchase of a motor vehicle. The settings under this object include the amount of the deposit, when the deposit is due, and when the full payment of the motor vehicle is due.\n\n**Note**: This object is not applicable if the seller is using business policies."
    payment_instructions: Optional[str] = Field(
        alias="paymentInstructions", default=None
    )
    "This field is used if the seller has any instructions related to payment instructions.\n\n**Note**: This field is not applicable if the seller is using business policies.\n\n**Maximum length**: 500 characters"
    payment_methods: Optional[list[ListingPaymentMethod]] = Field(
        alias="paymentMethods", default=None
    )
    "This array is used to specify one or more offline payment methods for listings that support offline transactions. Use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see the payment methods supported for a leaf category.\n\n**Note**: This array is not applicable if the seller is using business policies."


class CreateListingProductCategoriesInput(BaseModel):
    """This type is used to provide the eBay category for the seller product, and optionally, a secondary eBay category and eBay store categories. If a seller has an eBay store and does not specify a store category ID, eBay will automatically put that listing into the default *Other* category in the seller's eBay store."""

    primary_category_id: str = Field(alias="primaryCategoryId")
    "The eBay category ID for the primary category of the listing. This field is required unless an eBay catalog product is used, and the eBay category is defined in that catalog product. The [getCategoryTree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategoryTree) or [getCategorySubtree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategorySubtree) methods of the [Taxonomy API](https://developer.ebay.com/api-docs/sell/taxonomy/resources/methods) can be used to retrieve leaf category IDs. The **leafCategoryTreeNode** boolean field indicates which categories are leaf categories."
    secondary_category_id: Optional[str] = Field(
        alias="secondaryCategoryId", default=None
    )
    "The eBay category ID for the secondary category of the listing. This field is optional, but if specified, it must be a valid eBay leaf category. The [getCategoryTree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategoryTree) or [getCategorySubtree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategorySubtree) methods of the [Taxonomy API](https://developer.ebay.com/api-docs/sell/taxonomy/resources/methods) can be used to retrieve leaf category IDs. The **leafCategoryTreeNode** boolean field indicates which categories are leaf categories.\n\n**Note**: The secondary category must be different from the primary category."
    store_primary_category_id: Optional[str] = Field(
        alias="storePrimaryCategoryId", default=None
    )
    "The eBay store primary category ID of the listing. This field is optional, but if specified, it must be a valid eBay store category ID. If this field is not specified, the listing will be placed in the default *Other* category of the seller's eBay store. The [getStoreCategories](https://developer.ebay.com/api-docs/sell/stores/resources/store/methods/getStoreCategories) method of the [Stores API Overview](https://developer.ebay.com/api-docs/sell/stores/overview.html) can be used to retrieve the unique store category IDs for the seller.\n\n**Note**: eBay Stores can have up to three levels of store categories. Listings must only be placed in a store's terminal categories."
    store_secondary_category_id: Optional[str] = Field(
        alias="storeSecondaryCategoryId", default=None
    )
    "The eBay store secondary category ID of the listing. This field is optional, but if specified, it must be a valid eBay store category ID. The [getStoreCategories](https://developer.ebay.com/api-docs/sell/stores/resources/store/methods/getStoreCategories) method of the [Stores API Overview](https://developer.ebay.com/api-docs/sell/stores/overview.html) can be used to retrieve the unique store category IDs for the seller.\n\n**Note**: eBay Stores can have up to three levels of store categories. Listings must only be placed in a store's terminal categories."


class CreateListingProductIdentifiersInput(BaseModel):
    """This type is used to match to and leverage the product details of a product defined in eBay's product catalog. The user can directly provide the identifier of the eBay catalog product, or they can provide a GTIN value that can possibly be matched to an eBay catalog product. When an eBay catalog product is used, the product title, product description, item specifics, and stock photo defined for that product will be used in the resultant listing."""

    ebay_product_id: Optional[str] = Field(alias="ebayProductId", default=None)
    "The unique identifier of an eBay catalog product. If this field is provided, the title, description, item specifics, and stock photo defined for that eBay product will be used in the resultant listing, overriding the seller provided information. The [search](https://developer.ebay.com/api-docs/commerce/catalog/resources/product_summary/methods/search) method of the **Catalog API** can be used to search for eBay catalog products and get their IDs."
    global_identifiers: Optional["CreateListingGlobalProductIdentifiersInput"] = Field(
        alias="globalIdentifiers", default=None
    )
    "This object is used to specify a UPC, EAN, or ISBN value for a product, and optionally, try to match the value to an eBay catalog product so that the product details of that catalog product can be prefilled in the resultant listing. Some leaf categories require a GTIN, and the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method can be used to see if a leaf category requires a UPC, EAN, or ISBN."
    include_ebay_product_details: Optional[bool] = Field(
        alias="includeEbayProductDetails", default=True
    )
    "This field controls whether or not an eBay catalog product is leveraged to prefill a listing with that catalog product's details, including product title, product description, item specifics, and stock photo. If you want to use an eBay catalog product to populate your listing, you can either set this field to true or omit it entirely, as true is the default value. If you provide a GTIN (Global Trade Item Number) or eBay Product ID but do not want to use the corresponding eBay catalog product to prefill your listing, you must set this field to false. If set to false, you will be required to provide your own listing title, description, category, and at least one image. This is only applicable to single-SKU listings.\n\n**Default**: true"


class CreateListingProductInput(BaseModel):
    """This type is used to provide common product details for the listing, including title, description, listing category, condition, product aspects, images, and more."""

    aspects: Optional[list["NameValuesPairInput"]] = None
    "This array is used to set name-value pairs that define the product aspects. Most leaf categories require at least a few aspects, and the listing will fail if these are not provided. The [getItemAspectsForCategory](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getItemAspectsForCategory) method can be used to see which aspects are required, recommended, or optional for a leaf category. This method also returns typical values for an aspect name and will indicate if an aspect name supports multiple values or just one value. For a multiple-SKU listing, only the common aspects will be specified in this array, and the pivoting aspects (aka traits) will be specified at the item level.\n\n**Maximum length**: 65 characters for each aspect name and value"
    categories: Optional["CreateListingProductCategoriesInput"] = None
    "This object is used to provide the primary eBay category for the listing, and optionally, a secondary eBay category and eBay store categories. This object is required unless an eBay catalog product is used, and the eBay category is defined in that catalog product.\n\n**Note**: If a seller has an eBay store and does not specify a store category ID, eBay will automatically put that listing into the default *Other* category in the seller's eBay store."
    description: Optional[str] = None
    "This field is used to set the full description of the product or group of products. This field is required unless an eBay catalog product is being used and the product description is picked up from the catalog product instead. HTML markup and inline CSS can be used. However, a seller can not use any active content in their listing description. Active content includes animation or video via JavaScript, Flash, plug-ins, or form actions. All active content will be blocked/removed from a listing. Sellers are only allowed to provide links to product videos, freight shipping services, or other legally required information, and when providing these links in the listing description, the secure 'https' protocol must be used instead of 'http'. In addition, any valid links to sites outside of eBay should use the target=\"_blank\" attribute in the a href tag so a new browser window will be loaded when the link is clicked instead of buyers being redirected off of eBay.\n\n**Maximum length**: 500,000 characters (including all markup tags/CSS)"
    image_urls: Optional[list[str]] = Field(alias="imageUrls", default=None)
    "This array is used to specify a list of image URLs that will become photos in the listing's photo gallery. Most eBay categories support up to 24 photos per listing at no extra charge. The URLs used in this array must use 'https'. Either all eBay Picture Services (EPS) or all self-hosted picture URLs may be used in this array, but not a combination of both.\n\n**Maximum images allowed on a listing**: 24"
    item_condition: Optional["CreateListingItemConditionInput"] = Field(
        alias="itemCondition", default=None
    )
    "This object is used to express the condition of the item(s) in this listing. A large majority of eBay categories require a condition, and this condition is specified through a numeric identifier in the **conditionId** field. For non-new items, it is highly recommended that the **conditionDescription** field be used to provide specific details about the item's condition or 'wear and tear'. The **conditionDescriptor** array is used to provide condition details of graded and ungraded trading cards in a structured manner."
    listing_compatibilities: Optional["CreateListingItemCompatibilitiesInput"] = Field(
        alias="listingCompatibilities", default=None
    )
    "This array is used to define the motor vehicles or assemblies that are compatible with a Parts & Accessories item. This structured compatibility information helps buyers filter and find parts that are compatible with their specific vehicles. Year, Make, and Model are typical aspects used to identify a motor vehicle.\n\n**Maximum compatibilities allowed on a listing**: 3000"
    motor_vehicle_identifier: Optional["CreateListingMotorVehicleIdentifierInput"] = (
        Field(alias="motorVehicleIdentifier", default=None)
    )
    "This object is needed for motor vehicle listings to provide the Vehicle Identification Number (VIN) or the Vehicle Registration Mark (VRM) for the motor vehicle."
    title: Optional[str] = None
    "This field is used to add the product title displayed on the listing. This field is required unless the listing uses an eBay catalog product (in which case the title is obtained from the eBay catalog product) or if the listing is for a motor vehicle (in which case the vehicle’s Make, Model, and Year serve as the title).\n\n**Maximum length**: 80 characters"
    video_ids: Optional[list[str]] = Field(alias="videoIds", default=None)
    "This array is used to add a seller's video to the listing. A unique identifier for a seller's video is passed into this array to add a product video to the listing. Although a video can be added to a listing before it is in the `LIVE` state, the video won't be available for viewing in the listing until it does reach this state. To know more about the video upload process and various states for a video, see the [Media API documentation](https://developer.ebay.com/api-docs/sell/media/overview).\n\n**Note**: Currently, only one video may be added to each listing."


class CreateListingProductSafetyInput(BaseModel):
    """This type is used to provide product safety information for an item, including product safety statements and pictograms. The [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method can be used to see which leaf categories require or recommend product safety information."""

    additional_information: Optional[str] = Field(
        alias="additionalInformation", default=None
    )
    "This free-form text field is used to provide additional product safety information that goes beyond what is expressed through the pictogram(s) and/or safety statements.\n\n**Note**: This field cannot be used without the **pictogramCodes** and/or **statementCodes** arrays.\n\n**Maximum length**: 120 characters"
    pictogram_codes: Optional[list[str]] = Field(alias="pictogramCodes", default=None)
    "This array is used to provide one to four product safety pictogram codes, and if successful, the pictogram(s) associated with these codes will be displayed on the View Item page. The [getProductSafetyLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getProductSafetyLabels) method can be used to get these codes, and this method will also return the URLs to the pictograms so that these pictograms can be previewed before adding them to a listing.\n\n**Maximum number of pictogram codes allowed**: 4 pictograms\n\n**Maximum length of each pictogram code**: 15 characters"
    statement_codes: Optional[list[str]] = Field(alias="statementCodes", default=None)
    "This array is used to provide one to eight product safety statement codes, and if successful, the safety statements associated with these codes will be displayed on the View Item page. The [getProductSafetyLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getProductSafetyLabels) method can be used to get these codes and the safety statements associated with them.\n\n**Maximum number of statement codes allowed**: 8 statements\n\n**Maximum length of each statement code**: 15 characters"


class CreateListingRegionalProductCompliancePoliciesInput(BaseModel):
    """This type is used to attach one or more country-specific product compliance policies."""

    country_policies: list["CreateListingCountryPolicyInput"] = Field(
        alias="countryPolicies"
    )
    "This array is used to specify one or more country-specific product compliance policies.\n\n**Note**: Up to 6 separate product compliance policies are allowed per country."


class CreateListingRegionalTakebackPoliciesInput(BaseModel):
    """This type is used to provide country-specific takeback policies. Each country may only have one specific takeback policy."""

    country_policies: list["CreateListingCountryPolicyInput"] = Field(
        alias="countryPolicies"
    )
    "This array is used to specify a country-specific takeback policy. Each country may only have one country-specific takeback policy."


class CreateListingRegulatoryInput(BaseModel):
    """This type is used to provide various types of regulatory information for a listing, including energy efficiency labels, hazardous material information, product safety information, and more. Based on the listing category, sellers doing business in an EU country or Northern Ireland may be legally required to provide some of this regulatory information for listings."""

    document_ids: Optional[list[str]] = Field(alias="documentIds", default=None)
    "This array is used to attach one or more documents to the listing using their unique identifiers. The **Media API** is used to upload documents to a seller's account. See the [DocumentTypeEnum](https://developer.ebay.com/api-docs/commerce/media/types/api:DocumentTypeEnum) type of the **Media API** for the full list of supported document types.\n\n**Maximum number of document IDs allowed**: 10"
    energy_efficiency_label: Optional["CreateListingEnergyEfficiencyLabelInput"] = (
        Field(alias="energyEfficiencyLabel", default=None)
    )
    "This object is used to provide Energy Efficiency Label related information for such category types as appliances, smart phones, and tablets. Use the [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method to see which leaf categories require or recommend Energy Efficiency Label information."
    hazardous_material: Optional["CreateListingHazardousMaterialInput"] = Field(
        alias="hazardousMaterial", default=None
    )
    "This object is used to provide hazardous material related information about a product, including pictograms and statements. Use the [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method to see which leaf categories require or recommend hazardous material information."
    manufacturer: Optional["CreateListingManufacturerInput"] = None
    "This object is used to provide the name and contact information for the manufacturer of the item. As a part of General Product Safety Regulation (GPSR) requirements, sellers operating in, or shipping to EU-based countries or Northern Ireland are conditionally required to provide product manufacturer information in their eBay listings."
    product_safety: Optional["CreateListingProductSafetyInput"] = Field(
        alias="productSafety", default=None
    )
    "This object is used to provide product safety related information about a product, including pictograms and statements. Use the [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method to see which leaf categories require or recommend product safety information."
    repair_index_score: Optional[float] = Field(alias="repairIndexScore", default=None)
    "This field is used to provide the manufacturer's repair index score for a product. This value should be between 0.1 (extremely difficult to fix) to 10 (extremely easy to fix). A maximum of one digit to the right of the decimal point may be used. 0 or 0.0 should never be used as values as this would indicate that the product is not repairable.\n\n**Minimum value**: 0.1\n**Maximum value**: 10.0"
    responsible_persons: Optional[list["CreateListingResponsiblePersonInput"]] = Field(
        alias="responsiblePersons", default=None
    )
    "This array is used to provide the name and contact information for one or more responsible persons based in the EU. As a part of General Product Safety Regulation (GPSR) requirements, sellers operating in, or shipping to EU-based countries or Northern Ireland are conditionally required to provide either the product manufacturer or responsible person(s) contact information in their eBay listings. This array is only necessary if the product manufacturer contact is not based in an EU country.\n\n**Maximum number of EU responsible persons allowed**: 5"


class CreateListingResponsiblePersonInput(BaseModel):
    """This type is used to provide the name and contact information for one or more responsible persons based in the EU."""

    address: Optional["CreateListingBusinessEntityAddressInput"] = None
    "This object is used to provide a street address for a responsible person."
    company_name: str = Field(alias="companyName")
    "This field is used to provide the company name associated with the responsible person.\n\n**Maximum length**: 100 characters"
    contact: Optional["CreateListingBusinessEntityContactInput"] = None
    "This object is used to provide the phone number, email address, and/or the Contact/Support page URL for the responsible person. At least one of the three is required if a responsible person is supplied."
    person_types: list[str] = Field(alias="personTypes")
    "This array is required for each responsible person specified, and the only allowed value is `EU_RESPONSIBLE_PERSON`.\n\n**Maximum number of person types allowed**: 1"


class CreateListingReturnTermsInput(BaseModel):
    """This type is used to provide a domestic return policy or an international return policy (if the seller ships internationally) that is to be used for the listing. This type also has a **businessPolicyId** field that is used to associate a return business policy with the listing, and that must be used instead of the other fields in this type if the seller's account is opted into business policies."""

    business_policy_id: Optional[str] = Field(alias="businessPolicyId", default=None)
    "This field is used to specify a return business policy to use for the listing. If this field is used, none of the other fields in this object should be used since all return policy settings are configured in the business policy instead. The [getReturnPolicies](https://developer.ebay.com/api-docs/sell/account/resources/return_policy/methods/getReturnPolicies) method can be used to retrieve all return business policies defined for a seller on an eBay marketplace."
    domestic_return_terms: Optional["CreateListingReturnTermsOptionsInput"] = Field(
        alias="domesticReturnTerms", default=None
    )
    "This object is used to state the seller's domestic return policy for a listing, which includes whether or not the seller accepts returns for the item and the duration of the return period.\n\n**Note**: If the listing only has a domestic return policy set up, but the item is shipped internationally, the settings in this object will also apply to international returns.\n\n**Note**: This object is not applicable if the seller is using business policies."
    international_return_terms: Optional["CreateListingReturnTermsOptionsInput"] = (
        Field(alias="internationalReturnTerms", default=None)
    )
    "This object is used to state the seller's international return policy for a listing, which includes whether or not the seller accepts returns for the item and the duration of the return period.\n\n**Note**: This object is not applicable if the seller is using business policies."
    return_instructions: Optional[str] = Field(alias="returnInstructions", default=None)
    "This free-form text field is used to provide more details about a seller's return policy. Currently, this field is only supported on the EBAY_DE, EBAY_AT, EBAY_FR, EBAY_IT, and EBAY_ES marketplaces.\n\n**Note**: This field is not applicable if the seller is using business policies.\n\n**Maximum length**: 8000 (for EBAY_DE, EBAY_AT); 5000 (for EBAY_FR, EBAY_IT, EBAY_ES)"


class CreateListingReturnTermsOptionsInput(BaseModel):
    """This type is used to state the seller's domestic or international return policy for a listing, which includes whether or not the seller accepts returns for the item and the duration of the return period."""

    refund_method: Optional[ListingRefundMethod] = Field(
        alias="refundMethod", default=None
    )
    "This field specifies the refund method that will be used if the buyer returns the item. This field must be included if the seller accepts returns for the item. Currently, the only supported value for this field is `MONEY_BACK`.\n\n**Note**: Although `MONEY_BACK_OR_REPLACEMENT` is defined in the schema, replacement items are not currently supported in Returns flow, so `MONEY_BACK` is the only option."
    return_accepted: Optional[bool] = Field(alias="returnAccepted", default=False)
    "This field must be included and set to `true` if the seller accepts returns for the item or `false` if the seller does not accept returns for the item.\n\n**Default**: false"
    return_duration: Optional[ListingTimeDuration] = Field(
        alias="returnDuration", default=None
    )
    "This field specifies the amount of time the buyer has to return an item. The return duration begins when the item is marked 'delivered' at the buyer's specified ship-to location. This field must be included if the seller accepts returns for the item, and sets the number of days that a buyer has to return the item for a full refund. Supported values are `DAYS_14`, `DAYS_30`, and `DAYS_60`. The supported return periods can vary by category (with `DAYS_14` limited to just a few categories), and the [getReturnPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getReturnPolicies) method of the **Metadata API** can be used to see the supported return periods for a category."
    return_shipment_invoicee: Optional[str] = Field(
        alias="returnShipmentInvoicee", default=None
    )
    "This field specifies either the buyer or the seller as the party who pays for return shipping charges. This field must be included if the seller accepts returns for the item, and specifies the person responsible for return shipping costs if the item is returned due to a buyer remorse. See the [`Invoicee`] for the list of supported enumeration values. The seller is always responsible for return shipping costs when an item is being returned due to a Significantly not as described (SNAD) issue."


class CreateListingSellerContactHoursInput(BaseModel):
    """This type is used to specify the days and times when a seller may be contacted regarding a classified ad listing. This type is used by the **primarySellerContactHours** and **secondarySellerContactHours** objects and the days specified here should not overlap between the two."""

    any_time: Optional[bool] = Field(alias="anyTime", default=False)
    "This field can be included and set to `true` if the seller is available the full 24 hours on the days specified through the **supportOnDays** field. If this field is set to `true`, the **supportHoursStartAt** and **supportHoursEndAt** fields should not be used.\n\n**Default**: false"
    support_hours_end_at: Optional[str] = Field(alias="supportHoursEndAt", default=None)
    "This field is used to indicate the end time of support hours for the days specified through the **supportOnDays** field. Military time should be used here and times should be on the hour or half hour (e.g. 9:00, 9:30, etc.). The **supportHoursStartAt** and **supportHoursEndAt** fields are always used together and the **supportHoursEndAt** value should always be later than the **supportHoursStartAt** value.\n\n**Note**: If the **anyTime** is set to `true`, the **supportHoursStartAt** and **supportHoursEndAt** fields should not be used."
    support_hours_start_at: Optional[str] = Field(
        alias="supportHoursStartAt", default=None
    )
    "This field is used to indicate the start time of support hours for the days specified through the **supportOnDays** field. Military time should be used here and times should be on the hour or half hour (e.g. 9:00, 9:30, etc.). The **supportHoursStartAt** and **supportHoursEndAt** fields are always used together and the **supportHoursStartAt** value should always be earlier than the **supportHoursEndAt** value.\n\n**Note**: If the **anyTime** is set to `true`, the **supportHoursStartAt** and **supportHoursEndAt** fields should not be used."
    support_on_days: Optional[ListingDaysCode] = Field(
        alias="supportOnDays", default=None
    )
    "This field is used to specify the block of days that the support hours will apply to.\nSee the [`ListingDaysCode`] for the list of supported enumeration values."


class CreateListingSellerContactInput(BaseModel):
    """This type is used for classified ad listings, and provides contact information for the seller, including days and hours when the seller accepts inquiries from potential buyers."""

    address_line_1: Optional[str] = Field(alias="addressLine1", default=None)
    "This field is used to specify the first line of the street address of the seller."
    address_line_2: Optional[str] = Field(alias="addressLine2", default=None)
    "This field is used to specify the second line of the seller's street address. This field is not always used, but can be used for secondary address information such as 'Suite Number' or 'Apt Number'."
    contact_by_email_enabled: Optional[bool] = Field(
        alias="contactByEmailEnabled", default=False
    )
    "This field is used to indicate whether potential buyers can contact the seller via email. A value of `true` in this field indicates that potential buyers can contact the seller of the listing via email.\n\n**Default**: false"
    country: Optional[CountryAlpha2Code] = None
    "Two-letter [ISO 3166 Country Codes](https://www.iso.org/iso-3166-country-codes.html) to indicate which country the seller is located."
    county: Optional[str] = None
    "This field is used to specify the county where the seller resides."
    phone: Optional[str] = None
    "This field is used to specify the seller's phone number."
    primary_seller_contact_hours: Optional["CreateListingSellerContactHoursInput"] = (
        Field(alias="primarySellerContactHours", default=None)
    )
    "This object is used to provide the seller's primary support days and hours. This will generally be used to show support hours on weekdays. This object should always be provided to let potential buyers know when the seller may be contacted."
    secondary_seller_contact_hours: Optional["CreateListingSellerContactHoursInput"] = (
        Field(alias="secondarySellerContactHours", default=None)
    )
    "This object is used to provide the seller's secondary support days and hours. This will generally be used to show support hours on weekends if the support hours vary on weekends."


class CreateListingShippingOptionsInput(BaseModel):
    """This type is used to provide information on domestic and international shipping, including the shipping cost type used (flat vs. calculated) and the shipping service options available to ship the item. There is also a field to specify a shipping rate table to use against the listings and fields to apply a shipping discount."""

    combined_shipping_rule_id: Optional[str] = Field(
        alias="combinedShippingRuleId", default=None
    )
    "This field is included to apply a specific flat or calculated shipping discount for the listing. The numeric identifier for the shipping discount is passed into this field. The [GetShippingDiscountProfiles](https://developer.ebay.com/devzone/xml/docs/Reference/eBay/GetShippingDiscountProfiles.html) call can be used to retrieve the numeric IDs of the shipping discounts defined for the seller's account. The shipping cost type must match the shipping discount type being enabled or the shipping discount will not be active in the listing."
    cost_type: Optional[ListingShippingType] = Field(alias="costType", default=None)
    "This field sets the shipping cost type for locations within marketplace and outside of marketplace shipping. If this field is not included, the shipping cost type will default to flat-rate shipping. Note that all of the specified shipping services should support the shipping cost type specified here.\n\n**Note**: To specify local pick only option for listings, set this field to `NOT_SPECIFIED`.\n\n**Default**: FLAT"
    package_handling_cost: Optional[str] = Field(
        alias="packageHandlingCost", default=None
    )
    "This field can be included if the seller applies a flat-rate handling cost for shipping. This cost is in addition to whatever the final shipping cost is based on the buyer's location and selected shipping service option."
    promotional_shipping: Optional[bool] = Field(
        alias="promotionalShipping", default=False
    )
    "This field is included and set to `true` to enable a seller's promotional shipping discount for the listing. A seller can only have one promotional shipping discount active on a marketplace. The [GetShippingDiscountProfiles](https://developer.ebay.com/devzone/xml/docs/Reference/eBay/GetShippingDiscountProfiles.html) call can be used to retrieve the details of the promotional shipping discount, and the [SetShippingDiscountProfiles](https://developer.ebay.com/devzone/xml/docs/Reference/eBay/SetShippingDiscountProfiles.html) call can be used to add/modify the promotional shipping discount.\n\n**Default**: false"
    shipping_rate_table_id: Optional[str] = Field(
        alias="shippingRateTableId", default=None
    )
    "This field is included to apply a location within marketplace and outside of marketplace shipping rate table for the listing. Shipping rate tables let sellers customize flat-rate shipping costs based on buyer's location and selected shipping service level. The numeric identifier for the shipping rate table is passed into this field. The numeric IDs for a seller's shipping rate tables can be retrieved with the [getRateTables](https://developer.ebay.com/api-docs/sell/account/resources/rate_table/methods/getRateTables) method, and details on a specific shipping rate table can be retrieved with the [getRateTable](https://developer.ebay.com/api-docs/sell/account/v2/resources/rate_table/methods/getRateTable) method. The [updateShippingCost](https://developer.ebay.com/api-docs/sell/account/v2/resources/rate_table/methods/updateShippingCost) method can be used to modify the shipping costs for a shipping rate table.\n\n**Note**: The shipping cost type must be set to flat-rate to use a shipping rate table."


class CreateListingShippingPackageSpecificationsInput(BaseModel):
    """This type is used to provide information about the shipping package that will be used to ship the item, and includes package type, weight, and dimensions."""

    irregular_package: Optional[bool] = Field(alias="irregularPackage", default=False)
    "This field should be included and set to `true` if the package has an irregular or non-standard shape. A shipping carrier may charge additional handling fees for an irregular package.\n\n**Default**: false"
    measurement_system: Optional[MeasurementSystem] = Field(
        alias="measurementSystem", default=None
    )
    "The measurement system used by the marketplace for the package dimensions and weight. If the value is not supplied, the default measurement system for the marketplace will be used. See [`MeasurementSystem`] for the list of supported enumeration values."
    package_dimensions: Optional["CreateListingPackageDimensionsInput"] = Field(
        alias="packageDimensions", default=None
    )
    "This object is used to specify the dimensions of the shipping package."
    package_type: Optional[ListingPackageType] = Field(
        alias="packageType", default=None
    )
    "This field is used to indicate the type of package used to ship the item. See the [`ListingPackageType`] for the list of supported enumeration values."
    package_weight: Optional["CreateListingPackageWeightInput"] = Field(
        alias="packageWeight", default=None
    )
    "This object is used to specify the weight of the shipping package. The weight of the shipping package is required when the listing is using the calculated shipping cost type."


class CreateListingShippingServiceInput(BaseModel):
    """This type is used to set the list of domestic or international shipping service options that are available to the buyer for shipment of the item, and the costs associated with using each one. Each available shipping service option is identified through the **shippingServiceCode** field.

    **Maximum number of domestic shipping services**: 4

    **Maximum number of international shipping services**: 5"""

    additional_unit_shipping_cost: Optional[str] = Field(
        alias="additionalUnitShippingCost", default=None
    )
    "This field sets the flat-rate shipping cost to ship each additional unit of the item using the corresponding shipping service. This field is required for multiple-quantity, fixed price listings using flat-rate shipping. The cost specified in this field must be the same or lower than the cost specified in the **shippingCost** field, with the idea being that multiple quantities of the line item might be shipped in the same shipping package, decreasing the per-unit cost for shipping."
    included_ship_to_locations: Optional[list["ListingShippingLocationInput"]] = Field(
        alias="includedShipToLocations", default=None
    )
    "This array can be used to set the geographical regions or individual countries that the corresponding international shipping service operates in."
    rank: Optional[int] = None
    "The integer value specified here controls the order in which the corresponding shipping service will be displayed in the View Item page. This should be a positive integer from 1 to 4 for a shipping service that ships within the marketplace or from 5 to 9 for a shipping service that ships outside of marketplace. A rank value of `1` means it is the first shipping option displayed in the View Item page. If this field is not used, the rank and hence order of the shipping services will depend on the order they are specified under the **shippingServices** array."
    shipping_cost: Optional[str] = Field(alias="shippingCost", default=None)
    "This field sets the flat-rate shipping cost to ship one unit of the item using the corresponding shipping service. This field is required for each shipping service if flat-rate shipping is being used. This field must still be included and set to `0.0` if the corresponding shipping service is offered free of charge to the buyer."
    shipping_service_code: Optional[str] = Field(
        alias="shippingServiceCode", default=None
    )
    "This field identifies the domestic or international shipping service and is required for each specified shipping service. Use the [getShippingServices](https://developer.ebay.com/api-docs/sell/metadata/resources/shipping:marketplace/methods/getShippingServices) method to retrieve the full list of domestic and international shipping services supported on a marketplace. The enumeration values representing each shipping service option are returned in the [shippingService](https://developer.ebay.com/api-docs/sell/metadata/resources/shipping:marketplace/methods/getShippingServices#response.shippingServices.shippingService) fields of the **getShippingServices** response."


class CreateListingShippingTermsInput(BaseModel):
    """This type is used to provide information about where the item can be shipped, the shipping cost type, the shipping services offered, the handling time, applicable shipping discounts, and more."""

    business_policy: Optional["CreateShippingBusinessPolicyInput"] = Field(
        alias="businessPolicy", default=None
    )
    "This field is used to provide information about the shipping business policy to be used for the listing.\nIf this field is used, none of the other fields in CreateListingShippingTermsInput object should be used since all shipping settings are configured in the business policy instead. The [getFulfillmentPolicies](https://developer.ebay.com/api-docs/sell/account/resources/fulfillment_policy/methods/getFulfillmentPolicies) method can be used to retrieve all fulfillment business policies defined for a seller on an eBay marketplace."
    buyer_responsible_for_shipping: Optional[bool] = Field(
        alias="buyerResponsibleForShipping", default=True
    )
    "This field is only applicable to motor vehicle listings and indicates if the buyer is responsible for shipping or picking up the purchased vehicle.\n\n**Note**: This field is not needed if business policies are being used by the seller.\n\n**Default**: true"
    excluded_ship_to_locations: Optional[list["ListingShippingLocationInput"]] = Field(
        alias="excludedShipToLocations", default=None
    )
    "This array is used to specify locations where the seller will not ship the item. The values specified in this array can be continents, geographical regions, countries, or special locations within the marketplace. The **excludedShipToLocations** and **includedShipToLocations** lists should not contradict one another. If there is a contradiction between the shipping exclusions and inclusions, the exclusion usually takes precedence. This means if a location is both included and excluded, it will be treated as excluded.\n\n**Note**: This array is not needed if business policies are being used by the seller."
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration", default=None
    )
    "This field indicates how many business days that the seller needs to ship the item after payment is made by the buyer. The handling time is required by most categories. Top-rated sellers typically set the handling time to 0 or 1 day, but longer handling times are supported.\n\n**Note**: This field is not needed if business policies are being used by the seller."
    included_ship_to_locations: Optional[list["ListingShippingLocationInput"]] = Field(
        alias="includedShipToLocations", default=None
    )
    "This array is used to specify locations where the seller will ship the item. The values specified in this array can be geographical regions or countries. The **excludedShipToLocations** and **includedShipToLocations** lists should not contradict one another. If there is a contradiction between the shipping exclusions and inclusions, the exclusion usually takes precedence. This means if a location is both included and excluded, it will be treated as excluded.\n\n**Note**: This array is not needed if business policies are being used by the seller."
    marketplace_shipping_options: Optional["CreateListingShippingOptionsInput"] = Field(
        alias="marketplaceShippingOptions", default=None
    )
    "This object is used to provide information on shipping options local to the country of the marketplace, including the shipping cost type used (flat vs. calculated). There is also a field to specify a shipping rate table to use against the listings and fields to apply a shipping discount.\n\n**Note**: This object is not needed if business policies are being used by the seller."
    non_marketplace_shipping_options: Optional["CreateListingShippingOptionsInput"] = (
        Field(alias="nonMarketplaceShippingOptions", default=None)
    )
    "This object is used to provide information on shipping options not local to the country of the eBay marketplace, including the shipping cost type used (flat vs. calculated). There is also a field to specify a shipping rate table to use against the listings and fields to apply a shipping discount.\n\n**Note**: This object is not needed if business policies are being used by the seller."
    shipping_services: Optional[list["CreateListingShippingServiceInput"]] = Field(
        alias="shippingServices", default=None
    )
    "This array is used to provide information on one or more shipping services that are available to the buyer for shipment of the item, and the costs associated with using each one. Each available shipping service option is identified through the **shippingServiceCode** field.\n\n**Note**: Up to 10 shipping service options may be specified per listing, with up to five 'marketplace' shipping options and up to five 'non-marketplace' shipping options.\n\n**Note**: This array is not needed if business policies are being used by the seller."


class CreateListingTaxTermsInput(BaseModel):
    """This type is used to provide various tax information, including VAT rates, sales tax rates tor US territories and Canadian provinces, and special tax category codes."""

    sales_tax_applicable_to_shipping: Optional[bool] = Field(
        alias="salesTaxApplicableToShipping", default=False
    )
    "This field is included and set to `true` if the seller wants the sales tax rate for the jurisdiction to apply to the cumulative amount of item cost and shipping charges. This field is only applicable if the **salesTaxPercentage** and **salesTaxJurisdictionId** fields are also set.\n\n**Default**: false"
    sales_tax_jurisdiction_id: Optional[str] = Field(
        alias="salesTaxJurisdictionId", default=None
    )
    "This field is used to specify a US territory or a Canadian province that will be charged the sales tax rate specified in the **salesTaxPercentage** field. The supported US territories are `AS` (America Samoa), `GU` (Guam), `MP` (Northern Mariana Islands), `PW` (Palau), and `VI` (US Virgin Islands). The two-letter codes for Canadian provinces can be found here on the [Government of Canada](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/completing-slips-summaries/financial-slips-summaries/return-investment-income-t5/provincial-territorial-codes.html) website.\n\n**Note**: Sales tax rates are only applicable on the EBAY_US, EBAY_CA and EBAY_CAFR marketplaces."
    sales_tax_percentage: Optional[str] = Field(
        alias="salesTaxPercentage", default=None
    )
    "This field is used along with **salesTaxJurisdictionId** field to set the sales tax rate for a specific US territory or a Canadian province. The percentage set here will be applied to sale price as the sales tax for the line item. The value passed in is stored with a precision of 1 digits after the decimal point.\n\n**Note**: Sales tax rates are only applicable on the EBAY_US, EBAY_CA and EBAY_CAFR marketplaces."
    sales_tax_table_used: Optional[bool] = Field(
        alias="salesTaxTableUsed", default=False
    )
    "This field is included and set to `true` if the seller has an account level sales tax table set up and wishes to use the sales tax rates set up in that table. If this field is set to `true`, the values contained in the other sales tax fields (if set) in this object will be overridden by the values set in the sales tax table.\n\n**Default**: false"
    third_party_tax_category_code: Optional[str] = Field(
        alias="thirdPartyTaxCategoryCode", default=None
    )
    "This field is used to provide a special category of tax such as a recycling fee or disposal tax."
    vat_percentage: Optional[str] = Field(alias="vatPercentage", default=None)
    "This field is used to set the VAT (Value-added Tax) percentage rate that will be charged to buyers when an item is purchased from the listing. VAT is not applicable to all countries, including the US. Allowed VAT percentage rates can vary by region/country, so sellers should be aware of the rates they are legally required/allowed to charge, and they are responsible for charging the correct VAT rate. Only one digit is allowed to the right of the decimal point."
    vat_recognized_business_seller: Optional[bool] = Field(
        alias="vatRecognizedBusinessSeller", default=False
    )
    "This field should be included and set to `true` if the seller is registered on the listing site as a Business Seller and intends to use listing features that are offered to business users only. This field must be included and set to `true` if the **vatRestrictedToBusinessUser** field is also included and set to `true`.\n\n**Default**: false"
    vat_restricted_to_business_user: Optional[bool] = Field(
        alias="vatRestrictedToBusinessUser", default=False
    )
    "This field is included and set to `true` if a business seller wishes to make the listing exclusively available to potential buyers registered on eBay as business users. This feature is only applicable to business sellers residing in Germany, Austria, or Switzerland who are listing in a B2B VAT-enabled category on the eBay Germany (EBAY_DE), Austria (EBAY_AT), or Switzerland (EBAY_CH) marketplaces. To set this field as `true`, the **vatRecognizedBusinessSeller** field must also be included and set to `true`.\n\n**Default**: false"


class CreateListingTermsInput(BaseModel):
    """This type is used to provide listing terms details for the listing, including listing format, listing duration, item location, return policy, fulfillment terms, and more."""

    ads_seller_contact: Optional["CreateListingSellerContactInput"] = Field(
        alias="adsSellerContact", default=None
    )
    "This object is used for classified ad listings, and provides contact information for the seller, including days and hours when the seller accepts inquiries from potential buyers."
    best_offer_terms: Optional["CreateListingBestOfferTermsInput"] = Field(
        alias="bestOfferTerms", default=None
    )
    "This object is used if the seller wishes to make the **Best Offer** feature available for a fixed price or auction listing. Optionally, 'auto accept' and/or 'auto decline' price thresholds can be set up so a **Best Offer** can be automatically accepted or declined based on the value of the **Best Offer**.\n\n**Note**: Auction listings can use both the 'Buy it Now' or 'Best Offer' feature, but both cannot be used at the same time."
    buyer_restrictions: Optional["CreateListingBuyerRestrictionsInput"] = Field(
        alias="buyerRestrictions", default=None
    )
    "This object is used to block/disable a seller's account-level buyer restrictions and/or set a quantity limit per buyer threshold for a multiple-quantity, fixed price listing."
    charity: Optional["CreateListingCharityInput"] = None
    "This object is used if the seller wishes to donate a set percentage of each sale on the listing to a non-profit organization that is registered to receive donations on eBay's platform.\n\n**Note**: eBay for Charity is only supported on the eBay US, eBay UK, eBay Germany, and eBay Canada marketplaces."
    custom_policies: Optional["CreateListingCustomPoliciesInput"] = Field(
        alias="customPolicies", default=None
    )
    "This object is used to specify global or country-specific product compliance and/or takeback policies for a listing."
    fulfillment_terms: Optional["CreateListingFulfillmentTermsInput"] = Field(
        alias="fulfillmentTerms", default=None
    )
    "This object is used to provide details on how the item will be delivered to the buyer. The data under this object includes available shipping services, ship-to and excluded shipping locations, shipping costs, package details, and more. This object also has a **businessPolicyId** field that is used to associate a fulfillment business policy with the listing, and that must be used instead of the other fields in this object if the seller's account is opted into business policies."
    hide_participation: Optional[bool] = Field(alias="hideParticipation", default=False)
    "This field can be included and set to `true` if the seller wishes to make the listing private. With private listings, the eBay user and feedback scores for bidders and buyers are obfuscated to everyone except for the seller.\n\n**Default**: false"
    international_site_visibility: Optional[list[CrossBorderTradingRegion]] = Field(
        alias="internationalSiteVisibility", default=None
    )
    "This array can be used if the seller wishes to add or modify site visibility settings. With site visibility, sellers can choose to actively display their listing on one or more other eBay marketplaces for a small fee. Currently, this feature can only be used on the EBAY_US, EBAY_CA, EBAY_GB, and EBAY_IE marketplaces. EBAY_US and EBAY_CA listings can specify `UNITED_KINGDOM` in this array to have their listing displayed on the EBAY_GB and EBAY_IE marketplaces, and EBAY_GB and EBAY_IE listings can specify `NORTH_AMERICA` in this array to have their listing display on the EBAY_US and EBAY_CA marketplaces."
    item_location: "CreateListingItemLocationInput" = Field(alias="itemLocation")
    "This required object sets the actual physical location of the item(s) in this listing. The **country** field is always required, and then either the **location** or **postalCode** must be provided, but not necessarily both."
    lifecycle_terms: "CreateListingLifecycleTermsInput" = Field(alias="lifecycleTerms")
    "This object is used to set the duration of the listing, and can also be used to set a future date when the listing will become active. All listings require a **listingDurationInDays** value."
    listing_format: ListingFormatType = Field(alias="listingFormat")
    "This required field sets the listing format. See [`ListingFormatType`] for the list of supported enumeration values."
    local_listing_distance: Optional["CreateListingLocalDistanceInput"] = Field(
        alias="localListingDistance", default=None
    )
    "This object is needed if the seller is selling a motor vehicle through a Motors Local Listing. The value supplied in the **distance** field sets the radius of the area in which the vehicle will be available and exposed to interested local buyers. The seller's supplied **postalCode** or **location** field value will be used as the center point for this radius. You can use the [getMotorsListingPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getMotorsListingPolicies) method of the **Metadata API** to get the supported listing distance values for a leaf category. Seller provide the unit of measurement for the **distance** value through the **distanceUnit** field."
    lot_size: Optional[int] = Field(alias="lotSize", default=None)
    "This field is needed if the seller is selling a set of two or more similar/related items as a part of one listing. An example of a lot listing might be a collection of children's clothes. The value specified in this field will be the number of distinct items in the lot. Not all leaf categories support lot listings, and the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method can be used to see which leaf categories do support lot listings.\n\n**Minimum value**: 2\n\n**Maximum value**: 450,000"
    mapping_reference_id: Optional[str] = Field(
        alias="mappingReferenceId", default=None
    )
    "A reference identifier used to attribute the source of data across API families. This ID is returned in the response of the **listingPreviewsCreationTaskById** query of the **Inventory Mapping API**. To ensure continuity and traceability of the data flow, it is strongly recommend that you include this reference ID in any create, update, or relist mutation. Using this ID associates any mutations with the listing preview referenced to create or update the listing.\n\n**Maximum length**: 25"
    payment_terms: Optional["CreateListingPaymentTermsInput"] = Field(
        alias="paymentTerms", default=None
    )
    "This object is used to provide various payment terms and information for the listing, including offline payment methods and motor vehicle deposit information. This object also has a **businessPolicyId** field that is used to associate a payment business policy with the listing, and that must be used instead of the other fields in this object if the seller's account is opted into business policies. This object is optional for sellers not opted into business policies."
    regulatory: Optional["CreateListingRegulatoryInput"] = None
    "This object is used to provide various types of regulatory information for a listing, including energy efficiency labels, hazardous material information, product safety information, and more. Based on the listing category, sellers doing business in an EU country or Northern Ireland may be legally required to provide some of this regulatory information for listings."
    return_terms: Optional["CreateListingReturnTermsInput"] = Field(
        alias="returnTerms", default=None
    )
    "This object is used to provide a domestic return policy and an international return policy (if the seller ships internationally) that is to be used for the listing. This object also has a **businessPolicyId** field that is used to associate a return business policy with the listing, and that must be used instead of the other fields in this object if the seller's account is opted into business policies. With the exception of a few categories, this object is generally required even if the seller's *return policy* is to not accept returns."
    seller_custom_data: Optional[str] = Field(alias="sellerCustomData", default=None)
    "This field is used by the seller to provide custom, application-specific data associated with the listing. The string specified here is stored by eBay with the listing but it is not used by eBay in any way other than that.\n\n**Maximum length**: 32"
    tax_terms: Optional["CreateListingTaxTermsInput"] = Field(
        alias="taxTerms", default=None
    )
    "This object is used to provide various tax information, including VAT rates, sales tax rates to US territories and Canadian provinces, and special tax category codes."
    visual_enhancements: Optional["CreateListingVisualEnhancementsInput"] = Field(
        alias="visualEnhancements", default=None
    )
    "This object is used to enable listing upgrades such as bold titles in search results, Gallery Plus, or an added subtitle. Each of these listing upgrades will incur a small fee."


class CreateListingVariationImagesVaryByTraitInput(BaseModel):
    """This type is used to identify the main trait by which SKUs within a multiple-SKU listing differ, and to provide image URLs demonstrating the variations of this trait for each item variation."""

    trait_name: str = Field(alias="traitName")
    "The trait name by which pictures of the item variations vary. The specified trait will be used to determine which images to display when a buyer selects a variation in the View Item page. For example, if the trait is `Color`, then a corresponding product image in the **traitValueImages** array will be displayed when that color is selected in the View Item page. The trait name specified here must be one of the variation traits specified in the **variationTraits** array."
    trait_value_images: list["CreateListingVariationTraitValueImageInput"] = Field(
        alias="traitValueImages"
    )
    "This array is used to provide an array of one or more image URLs for each available value of the trait. So, if the trait is `Color`, each of the available colors would be specified through the **traitValue** field, and then each color would have at least one image URL specified through the *traitImageUrls** array."


class CreateListingVariationsInput(BaseModel):
    """This type is used to define name-value pairs for the traits where each SKU within a multiple-SKU listing differs, such as `Color` and `Size`. Each available color and each available size will be listed through the **variationTraits** array. If the listing featured t-shirts, each variation within that listing would have a unique color and size combination such as `Blue, Large`."""

    images_vary_by_trait: Optional["CreateListingVariationImagesVaryByTraitInput"] = (
        Field(alias="imagesVaryByTrait", default=None)
    )
    "This object identifies the main trait by which variations differ, and provides image URLs demonstrating the variations of this trait for each variation. For example, the varying trait may be `Color`, and image URLs would be provided showcasing the different color of each variation."
    variation_traits: list["NameValuesPairInput"] = Field(alias="variationTraits")
    "This array provides the names of the varying traits and the available values for each of these traits. For example, one trait might be `Color`, and all of the available colors would be specified in the corresponding **values** array. Another trait might be `Size`, and all of the available sizes would be specified in the corresponding **values** array. If the multiple-SKU listing has two varying traits such as `Color` and `Size`, each variation would have a different combination of each of these traits, such as a `Large, Red` shirt.\nThe [getItemAspectsForCategory](https://developer.ebay.com/api-docs/commerce/taxonomy/resources/category_tree/methods/getItemAspectsForCategory) method of the **Taxonomy API** can be used to retrieve aspects that are optional, recommended or required for a specific category. The  [fetchItemAspects](https://developer.ebay.com/api-docs/commerce/taxonomy/resources/category_tree/methods/fetchItemAspects) method in the **Taxonomy API** works similarly but is processed asynchronously and provides optional, recommended or required aspects every leaf category on an eBay marketplace. The [fetchItemAspects](https://developer.ebay.com/api-docs/commerce/taxonomy/resources/category_tree/methods/fetchItemAspects) method can be paired up with the **Taxonomy SDK** to help maintain an up-to-date list of aspects for each leaf category.\n\n**Maximum number of traits**: 5\n\n**Maximum values per trait**: 50\n\n**Maximum length of each trait name and value**: 65 characters"


class CreateListingVariationTraitValueImageInput(BaseModel):
    """This type is used to provide an array of one or more image URLs for each available value of the trait. So, if the trait is `Color`, each of the available colors would be specified through the **traitValue** field, and then each color would have at least one image URL specified through the **traitImageUrls** array."""

    trait_image_urls: list[str] = Field(alias="traitImageUrls")
    "An array of one or more images that demonstrate the corresponding **traitValue**. For example, if the **traitName** is `Color` and the **traitValue** is `Red`, the image(s) would show a red variation of the product. Depending on the product, one image per variation may be enough, but multiple images may be specified for each **traitValue**. For example, it is possible that a seller would want to show the front and back of each shirt in each color.\n\n**Note**: All images, whether they are hosted by eBay Picture Server (EPS) or self-hosted, must comply with eBay picture requirements. eBay Picture Server (EPS) and self-hosted picture URLs should not be mixed, and all URLs must use 'https' and not 'http'.\n\n**Maximum number of images per trait value**: 12"
    trait_value: str = Field(alias="traitValue")
    "The trait value of the corresponding image(s) in the **traitImageUrls** array. If the **traitName** is `Color`, values in this field may include *Red*, *Blue*, *Green*, etc. At least one of the variations within the multiple-SKU listing must have this value.\n\n**Maximum length**: 65 characters"


class CreateListingVisualEnhancementsInput(BaseModel):
    """This type is used to enable listing upgrades such as bold titles in search results, Gallery Plus, or an added subtitle. Each of these listing upgrades will incur a small fee."""

    bold_title: Optional[bool] = Field(alias="boldTitle", default=False)
    "This field is included and set to `true` if the seller wants the listing title to be in boldface type in search results for greater visibility. Applicable listing fees apply.\n\n**Note**: This feature cannot be enabled for a motor vehicle listing as motor vehicle listing titles are automatically generated by eBay based on Year, Make, Model, and other aspects of the vehicle such as engine type and trim.\n\n**Default**: false"
    gallery_plus: Optional[bool] = Field(alias="galleryPlus", default=False)
    "This field is included and set to `true` if the seller wants to use the Gallery Plus feature. With Gallery Plus, a larger gallery image of the item is displayed in search results.\n\n**Note**: This feature cannot be enabled for a motor vehicle listing.\n\n**Default**: false"
    subtitle: Optional[str] = None
    "This field is used to provide a customized subtitle for the listing. By using a subtitle, more keywords can be provided and search results may be improved.\n\n**Maximum length**: 55 characters"


class CreateOrderCancellationInput(BaseModel):
    """This input type defines the payload for the **createOrderCancellation** mutation, identifying the order to cancel, providing a reason, and whether to relist all items."""

    contract_cancellation_reason: ContractCancellationSellerReasonInput = Field(
        alias="contractCancellationReason"
    )
    "The reason for canceling the order (for example, `OUT_OF_STOCK` or `BUYER_REQUESTED`)."
    order_id: str = Field(alias="orderId")
    "The unique identifier of the order to cancel."
    relist_all_items: bool = Field(alias="relistAllItems", default=False)
    "This boolean field controls whether or not to relist all line items from the canceled order.\n\n**Note**: This value must be `false` if the **contractCancellationReason** is set to `OUT_OF_STOCK`.\n\n**Default**: `false`"


class CreateOrReplaceUserNoteInput(BaseModel):
    """The base request type for the **createOrReplaceUserNote** mutation. This type is used to define the content of the new or updated user note, and the item or order line item for which the user note will be attached. The specified item ID or order line item ID will create a new user note; if a note already exists for a specified value, it will be replaced."""

    item_id: str = Field(alias="itemId")
    "The unique identifier of the purchasable item in a single-SKU or multiple-SKU listing for which the user note is being created or updated. If the item is part of a multi-SKU listing, the identifier of the variation is required."
    order_line_item_id: Optional[str] = Field(alias="orderLineItemId", default=None)
    "The unique identifier of the order line item for which the user note is being created or updated."
    user_note: str = Field(alias="userNote")
    "The text content of the user note being created or updated.\n\n**Maximum length**: 255 characters"


class CreatePurchaseQuoteCancellationInput(BaseModel):
    """This input type defines the payload for the **createPurchaseQuoteCancellation** mutation, identifying the purchase quote to cancel, providing a reason, and whether to relist all items."""

    contract_cancellation_reason: ContractCancellationSellerReasonInput = Field(
        alias="contractCancellationReason"
    )
    "An enumerated value that provides the reason for canceling the purchase quote (for example, `OUT_OF_STOCK` or `BUYER_REQUESTED`)."
    purchase_quote_id: str = Field(alias="purchaseQuoteId")
    "The unique identifier of the purchase quote to cancel."
    relist_all_items: bool = Field(alias="relistAllItems", default=False)
    "This boolean field controls whether or not to relist all line items from the canceled purchase quote.\n\n**Note**: This value must be `false` if the **contractCancellationReason** is set to `OUT_OF_STOCK`.\n\n**Default**: `false`"


class CreatePurchaseQuoteInput(BaseModel):
    """This input is used by seller to create a new purchase quote when using the **createPurchaseQuote** mutation."""

    email_copy_to_seller: Optional[bool] = Field(
        alias="emailCopyToSeller", default=False
    )
    "This boolean field is used to control whether or not the seller should receive an email copy of the new purchase quote sent to the buyer. If this field is included and set to 'true', the seller will receive a copy of the new purchase quote in their eBay Inbox.\n\n**Default value**: false"
    line_items: list["PurchaseQuoteItemInput"] = Field(alias="lineItems")
    "This array is used to provide two or more item commitment identifiers that will become a part of the new purchase quote. A comma is used as a delimiter for each item commitment identifier."
    logistics_options: "PurchaseQuoteLogisticsOptionInput" = Field(
        alias="logisticsOptions"
    )
    "This object is used to add or modify available shipping or pickup logistics options provided by the seller."
    message_to_buyer: Optional[str] = Field(alias="messageToBuyer", default=None)
    "This field allows the seller to provide a custom message to the buyer regarding the new purchase quote.\n\n**Maximum length**: 512 characters"
    total: Optional["PurchaseQuoteTotalsInput"] = None
    "This object is used to add or modify handling charges and/or a shipping discount for a purchase quote."


class CreateSecondChanceListingInput(BaseModel):
    """The base type of the **createSecondChanceListing** mutation. A Second Chance Offer is an offer that a seller makes to a buyer who was a competitive bidder on a recently ended auction listing."""

    listing_identifier: "ListingIdentifierInput" = Field(alias="listingIdentifier")
    "This object is used to identify a recently ended listing from which a Second Chance listing will be derived from. The user can either identify the ended listing using its **listingId** value or the item's **sku** value (if defined)."
    listing_terms: "SecondChanceListingTermsInput" = Field(alias="listingTerms")
    "This object is used to set the duration of the Second Chance listing. For auctions involving motor vehicles or other high-priced items where the Reserve Price was never met and there was no winning bidder, the **fixedPrice** should be included. Otherwise, the Second Chance listing price automatically defaults to the recipient user's highest bid during the ending auction and the **fixedPrice** should not be included."
    marketplace: ListingMarketplace
    "The marketplace identifier of the listing. See [`ListingMarketplace`] enum for supported values."
    options: Optional["ListingOptionsInput"] = None
    "This object allows a user to run a **createSecondChanceListing** mutation in validation mode, which means that the listing object will be validated, but a successful mutation will not create the Second Chance Offer."
    recipient_user_id: str = Field(alias="recipientUserId")
    "The eBay User ID of the bidder who will receive the Second Chance Offer. This user must have made at least one qualifying bid in the ended auction listing."
    seller_message: Optional[str] = Field(alias="sellerMessage", default=None)
    "This field can be used if the seller wishes to share a message with the buyer about why the offer is being made and perhaps highlighting the conditions of the offer. The recipient will get this offer in eBay Inbox, and the text provided here will be included in that email.\n\n**Note**: The provided message can not contain HTML markup, asterisks, or quotes.\n\n**Maximum length**: 1000 characters"


class CreateShippingBusinessPolicyInput(BaseModel):
    """This input type is used to provide information of shipping business policy to be used for the listing. If this field is used, none of the other fields in **CreateListingShippingTermsInput** object should be used since all shipping settings are configured in the business policy instead. The [getFulfillmentPolicies](https://developer.ebay.com/api-docs/sell/account/resources/fulfillment_policy/methods/getFulfillmentPolicies) method can be used to retrieve all fulfillment business policies defined for a seller on an eBay marketplace."""

    business_policy_id: str = Field(alias="businessPolicyId")
    "This field is used to specify a fulfillment business policy to use for the listing. If this field is used, none of the other fields in this object should be used since all shipping settings are configured in the business policy instead. The [getFulfillmentPolicies](https://developer.ebay.com/api-docs/sell/account/resources/fulfillment_policy/methods/getFulfillmentPolicies) method can be used to retrieve all fulfillment business policies defined for a seller on an eBay marketplace."
    override_shipping_options: Optional[
        list["CreateListingOverrideShippingOptionInput"]
    ] = Field(alias="overrideShippingOptions", default=None)
    "This array is used to override the shipping costs for one or more shipping service options defined in the fulfillment terms being used for the listing."


class CustomListItemsInput(BaseModel):
    """This type is used to specify the input parameters for retrieving items from a specific custom Watchlist.

    **Note**: All parameters are optional. If not provided, default values will be used."""

    pagination: Optional["PageInfoInput"] = None
    "This object can be used to specify optional pagination settings used to control page size and navigate through multiple pages of results. If pagination settings are not provided through this input, default pagination parameters will be applied."


class DateTimeRangeInput(BaseModel):
    """This type is used to set the time range if a **dateRange** filter is used. All item commitments either created or updated within this time range are retrieved."""

    end_date_time: str = Field(alias="endDateTime")
    "An ISO 8601 standard timestamp, using UTC time zone. All item commitments created or updated on this or before this date, and after or on the date in the **startDateTime** field are retrieved.\n\n**Note**: This date must be a later date than the date in the **startDateTime** field or an error will occur.\n\n**Format**: YYYY-MM-DDTHH:MM:SSZ\n\n**Example**: 2025-12-16T14:30:00Z"
    start_date_time: str = Field(alias="startDateTime")
    "An ISO 8601 standard timestamp, using UTC time zone. All item commitments created or updated on this or after this date, and before or on the date in the **endDateTime** field are retrieved.\n\n**Note**: This date must be an earlier date than the date in the **endDateTime** field or an error will occur.\n\n**Format**: YYYY-MM-DDTHH:MM:SSZ\n\n**Example**: 2025-12-12T14:30:00Z"


class DeclineCancellationFulfillmentDetailsInput(BaseModel):
    """This input type provides the fulfillment details used to support and explain declining the cancellation."""

    shipment_tracking_details: Optional[
        list["DeclineCancellationShipmentTrackingDetailsInput"]
    ] = Field(alias="shipmentTrackingDetails", default=None)
    "The tracking number provided by the shipping carrier for this fulfillment."
    shipped_at: Optional[str] = Field(alias="shippedAt", default=None)
    "The optional timestamp when the seller shipped the item."


class DeclineCancellationShipmentTrackingDetailsInput(BaseModel):
    """This input type provides the shipment tracking details for a declined cancellation."""

    shipment_tracking_number: str = Field(alias="shipmentTrackingNumber")
    "The tracking number provided by the shipping carrier for this shipment. Ensure accuracy as the buyer will use this number to track the shipment and the number cannot be verified by eBay.\n\nRequired if you include the **shippingCarrierCode** field.\n\n**Format**: Alphanumeric\n**Maximum length**: 512 characters"
    shipping_carrier_code: str = Field(alias="shippingCarrierCode")
    "The code or identifier for the shipping carrier handling the shipment.\n\nRequired if you include the **shipmentTrackingNumber** field."


class DeclineContractCancellationInput(BaseModel):
    """This input type defines the payload for the **declineContractCancellation** mutation. It specifies the cancellation to decline and optionally includes fulfillment information."""

    cancellation_id: str = Field(alias="cancellationId")
    "The unique identifier of the contract cancellation request to decline."
    fulfillment_details: Optional["DeclineCancellationFulfillmentDetailsInput"] = Field(
        alias="fulfillmentDetails", default=None
    )
    "Optional additional fulfillment details for the contract cancellation decline, such as the dates shipped and tracking information."


class DeclineOfferInput(BaseModel):
    """The base request type for the **declineOffer** method. This type defines the input information needed for declining an active offer. This includes the item ID and offer ID associated with the offer being declined, as well as an optional message explain why the offer was not accepted."""

    item_id: str = Field(alias="itemId")
    "The unique identifier of the purchasable item for which the offer is being declined."
    message: Optional[str] = None
    "An optional message explaining the reason the offer was declined. This message will be visible to the seller and can be used to explain why the offer was not accepted.\n\n**Maximum length**: 250 characters"
    offer_id: str = Field(alias="offerId")
    "The unique identifier of the offer being declined. The offer must have the 'PENDING' status and the user must be authorized to decline it."


class DeclineReturnInput(BaseModel):
    """This input type defines the payload for the **declineReturn** mutation which is used by the sender to decline a return with comments."""

    declination_note: Optional[str] = Field(alias="declinationNote", default=None)
    "The optional text to include in the reply (from the sender to the buyer) regarding the overall decline. The message is stored as provided and not localized.\n\n**Minimum length:** 1 character\n\n**Maximum length**: 500 characters"
    return_id: str = Field(alias="returnId")
    "The unique identifier of the return request to decline. This must be a valid return ID that the seller has permission to access."


class DeleteSellerReturnRuleInput(BaseModel):
    """This input type defines the payload for the **deleteSellerReturnRule** mutation, which deletes a rule. Once deleted:
    - the rule is no longer active and will not be evaluated
    - the rule cannot be modified or re-enabled"""

    rule_id: str = Field(alias="ruleId")
    "The unique identifier of the rule to delete.\n\n**Note**: Deletion is permanent. Once deleted, the rule is no longer active, will not be evaluated, and cannot be modified or re-enabled."


class DeleteUserNoteInput(BaseModel):
    """The base request type for the **deleteUserNote** mutation. This type defines the item or order line item for which the user note will be deleted. The input must specify the exact same item ID or order line item ID specified when creating the user note. If not, the mutation will fail."""

    item_id: str = Field(alias="itemId")
    "The unique identifier of the purchasable item in a single-SKU or multiple-SKU listing for which the user note is being deleted."
    order_line_item_id: Optional[str] = Field(alias="orderLineItemId", default=None)
    "The unique identifier of the order line item for which the user note is being deleted. This field must be used if the user note being deleted is associated with a specific order line item."


class EndListingInput(BaseModel):
    """This type is used to specify which listing to end and the reason for ending it."""

    end_listing_reason: EndListingReason = Field(alias="endListingReason")
    "The field is used to provide the seller's reason to end the listing. See the [`EndListingReason`] for the list of supported enumeration values."
    listing_identifier: "ListingIdentifierInput" = Field(alias="listingIdentifier")
    "This object is used to identify the listing to be ended. It can either be identified with the **listingId** or the SKU value if defined in the active listing."


class ExternalProductDetailsAspectInput(BaseModel):
    """This type is used to specify product aspect name-value pairs of an external product. Each aspect is defined by a name and a list of one or more values. The maximum number of aspects allowed is 50."""

    name: str
    "The name of the aspect for the external product.\n\n**Maximum length**: 100 characters"
    values: list[str]
    "An array of one or more corresponding values for the aspect.\n\n**Maximum length**: 100 characters"


class ExternalProductDetailsInput(BaseModel):
    """This type is used to provide details of external products. Product details include title, images, product identifiers, product aspects, category name, and SKU value.

    If product aspects are provided, a category name must also be provided or a listing preview cannot be generated for that external product. A SKU is optional, but it is highly recommended as it acts as a key to track/identify different external products. Include as many fields as possible to increase chances of creating higher-quality eBay listing previews."""

    aspects: Optional[list["ExternalProductDetailsAspectInput"]] = None
    'An array of product aspect name-value pairs for the external product. If the array is included, it is required that it contain no null entries. Some aspects will only have one value and other aspects will have multiple values. **Example** `[{"name":"Color","values":["Black","Red"]},{"name":"Storage Capacity","values":["64GB"]}]`'
    category_name: Optional[str] = Field(alias="categoryName", default=None)
    'The listing category of the external product. A simple category name can be supplied here such as "Smart Watches", or you can provide the path to the category, such as /Electronics/Cell Phones & Accessories/Smart Watches.`'
    external_product_identifier_input: Optional["ExternalProductIdentifierInput"] = (
        Field(alias="externalProductIdentifierInput", default=None)
    )
    "This object is used to provide a Global Trade Identifier Number (GTIN) for an external product. If a GTIN value is provided for an external product, no other data under **externalProductDetails** shall be provided."
    images: Optional[list[str]] = None
    "An array of image URLs provided for the external product. Each provided image must be a valid URL that uses 'https'.  If the array is included, it is required that it contain no null entries.\n\n**Maximum images**: 24"
    sku: Optional[str] = None
    "The SKU (Stock Keeping Unit) of the external product. This value is a seller-defined identifier for the product. This is an optional field, but it is highly recommended as it acts as a key to track/identify different external products."
    title: Optional[str] = None
    "The title of the external product. The title field should not contain HTML or JavaScript code. Any HTML characters will be treated as plain text. The title should be a string of characters, with support for all characters in the Unicode character set. An example of a title is **`Apple iPhone 11 Pro Max`**.\n\n**Maximum length**: 250 characters"


class ExternalProductIdentifierInput(BaseModel):
    """This type is used to provide a Global Trade Identifier Number (GTIN) for an external product."""

    product_id: str = Field(alias="productId")
    "The GTIN value of the external product, corresponding to the GTIN type specified in the **productType** field. The pattern of characters in this field should match the **productId** type."
    product_type: ExternalProductIdentifierEnum = Field(alias="productType")
    "The GTIN type of the external product. `UPC`, `ISBN`, and `EAN` are the supported values and one of these should be specified in this field."


class InquiryShipmentCarrierInput(BaseModel):
    """This type represents a shipping carrier used for order inquiry. It includes the eBay-standard carrier code and, when applicable, the name of an unsupported carrier."""

    carrier_code: str = Field(alias="carrierCode")
    "The eBay-standard code representing the shipping carrier. This value must match one of the supported eBay **carrierCodes**. If the carrier is not officially supported or recognized by eBay Marketplace, use the special value `UNSUPPORTED`. In that case, provide the carrier name in the **unsupportedCarrierName** field."
    unsupported_carrier_name: Optional[str] = Field(
        alias="unsupportedCarrierName", default=None
    )
    "The carrier name as provided by the user, when the carrier is not recognized by eBay Marketplace.\n\n**Note**: This field is only applicable if **carrierCode** is set to `UNSUPPORTED`."


class InquiryShipmentTrackingInput(BaseModel):
    """This type is used to provide carrier and tracking details for the shipment associated with an order inquiry."""

    shipping_carrier: "InquiryShipmentCarrierInput" = Field(alias="shippingCarrier")
    "The standardized carrier code associated with the shipment (e.g., `UPS`, `USPS`, `FEDEX`)."
    tracking_number: str = Field(alias="trackingNumber")
    "The tracking number provided by the shipping carrier.\n\n**Maximum length**: 500"


class ItemBiddingActivityInput(BaseModel):
    """Input object for **itemBiddingActivity** query."""

    item_id: str = Field(alias="itemId")
    "The unique identifier of the item for which the auction details are being requested."


class ItemCommitmentsByIdsInput(BaseModel):
    """This input type is used to specify up to 100 item commitment identifiers to retrieve those item commitments."""

    item_commitment_ids: list[str] = Field(alias="itemCommitmentIds")
    "This array accepts up to 100 item commitment identifiers, each delimited by a comma."


class ItemCommitmentsDateRangeInput(BaseModel):
    """This type is used when the **dateRange** filter is used in a query. A starting and ending time sets the date range, and all item commitments either created or updated within this time range are retrieved."""

    date_time_range: "DateTimeRangeInput" = Field(alias="dateTimeRange")
    "This object is used to set the time range. All item commitments either created or updated within this time range are retrieved."
    date_type: ItemCommitmentsDateType = Field(alias="dateType")
    "The enumeration value here controls whether retrieved item commitments are item commitments that were created within this date range or updated within this date range. The supported values are:\n- `CREATED`\n- `UPDATED`"


class ItemCommitmentsFilterInput(BaseModel):
    """This input type includes the filters that can be used for an **itemCommitments** query. The **listingId** field can be used to retrieve item commitment(s) for a specific listing, or one or more of the boolean fields can be used to retrieve item commitments in certain states.

    **Note**: The default value for the **includeActive** boolean fields is `true`, but the default value for all other boolean fields is `false`."""

    include_abandoned: bool = Field(alias="includeAbandoned", default=False)
    "Include this field and set to `true` to include abandoned item commitments in the output, or set to `false` (or omit field) to exclude abandoned item commitments.\n\n**Default**: false"
    include_active: bool = Field(alias="includeActive", default=True)
    "Include this field and set to `true` (or omit field) to include active item commitments in the output, or set to `false` to exclude active item commitments.\n\n**Default**: true"
    include_cancelled: bool = Field(alias="includeCancelled", default=False)
    "Include this field and set to `true` to include cancelled item commitments in the output, or set to `false` (or omit field) to exclude cancelled item commitments.\n\n**Default**: false"
    include_completed: bool = Field(alias="includeCompleted", default=False)
    "Include this field and set to `true` to include completed item commitments in the output, or set to `false` (or omit field) to exclude completed item commitments.\n\n**Default**: false"
    include_locked: bool = Field(alias="includeLocked", default=False)
    "Include this field and set to `true` to include locked item commitments in the output, or set to `false` (or omit field) to exclude locked item commitments.\n\n**Default**: false"
    listing_id: Optional[str] = Field(alias="listingId", default=None)
    "Use this field to restrict results to item commitments that are associated with a specific eBay listing."


class ItemCommitmentsFirstFilterInput(BaseModel):
    """This type is used to provide one or more filters for the query, including a **listingId** filter, a date range filter, and filters based on states. Sort parameters are also available."""

    date_range: "ItemCommitmentsDateRangeInput" = Field(alias="dateRange")
    "This object is used to set a date range filter. Only item commitments created or updated within this date range are returned."
    filter_: "ItemCommitmentsFilterInput" = Field(
        alias="filter",
        default_factory=lambda: globals()["ItemCommitmentsFilterInput"].model_validate(
            {
                "includeAbandoned": False,
                "includeActive": True,
                "includeCancelled": False,
                "includeCompleted": False,
                "includeLocked": False,
            }
        ),
    )
    "This object includes the filters that can be used for an **itemCommitments** query. The **listingId** field can be used to retrieve item commitment(s) for a specific listing, or one or more of the boolean fields can be used to retrieve item commitments in certain states.\n\n**Note**: The default value for the **includeActive** boolean field is `true`, but the default value for all other boolean fields is `false`."
    sort: "ItemCommitmentsSortInput"
    "This object is used to control how item commitments are sorted in the query response."


class ItemCommitmentsFirstPageInput(BaseModel):
    """This type is used in a **sellerItemCommitments** or **buyerItemCommitments** query to provide one or more filters and to control the amount of item commitments that are returned per page of results."""

    filter_: "ItemCommitmentsFirstFilterInput" = Field(alias="filter")
    "This object is used to provide one or more filters for the query, including a **listingId** filter, a date range filter, and filters based on states. Sort parameters are also available."
    max_page_size: int = Field(alias="maxPageSize")
    "This field is used to control the amount of item commitments that are returned per page of results. If this field is not used, up to 200 item commitments are returned per page.\n\n**Minimum value**: 1\n\n**Maximum value**: 200"


class ItemCommitmentsInput(BaseModel):
    """This input type is used when retrieving item commitments for an authenticated seller or buyer. The **itemCommitmentsFirstPage** object is used for an initial search of item commitments, and includes parameters to retrieve item commitments in specific states and/or from a specific listing, as well as a field to control the number of item commitments retrieved per page of results. The **itemCommitmentsPage** object is used for a subsequent search of item commitments, and allows the user to retrieve the next or previous page of results if the query produced multiple pages of results.

    **Note**: Either the **itemCommitmentsFirstPage** object or the **itemCommitmentsPage** object may be used, but not both."""

    item_commitments_first_page: Optional["ItemCommitmentsFirstPageInput"] = Field(
        alias="itemCommitmentsFirstPage", default=None
    )
    "This object is used for the initial query of item commitments, and includes parameters to retrieve item commitments in specific states and/or from a specific listing, as well as a field to control the number of item commitments retrieved per page of results."
    item_commitments_page: Optional["PageInfoInput"] = Field(
        alias="itemCommitmentsPage", default=None
    )
    "This object is used for a subsequent search of item commitments, and allows the user to retrieve the next or previous page of results if the query produced multiple pages of results."


class ItemCommitmentsSortInput(BaseModel):
    """This type is used to control how item commitments are sorted in the query response."""

    sort_field: ItemCommitmentsSortField = Field(alias="sortField")
    "The enumeration value here controls whether item commitments are sorted according to creation date or last update action. The supported values are:\n- CREATED_AT\n- UPDATED_AT\n\n**Default**: CREATED_AT"
    sort_order: SortOrder = Field(alias="sortOrder")
    "The enumeration value here controls whether item commitments are sorted in descending (most recent first) or ascending order. The supported values are:\n- DESC\n- ASC\n\n**Default**: DESC"


class KeepItemPartialRefundTermInput(BaseModel):
    """This type defines the terms for a partial-refund on a specific return line item in a keep-item offer."""

    item_price_refund_percentage: int = Field(alias="itemPriceRefundPercentage")
    "The percentage of the item's price to refund (1–99). For example, if `20`, this means refund the seller to refund 20% of the item price if the buyer accepts and keeps the item."
    item_shipping_price_waived: bool = Field(
        alias="itemShippingPriceWaived", default=False
    )
    "If `true`, the original outbound shipping charge for this item as part of the offer is waived; if `false`, it is not waived."
    return_line_item_id: str = Field(alias="returnLineItemId")
    "The unique identifier of the return line item ID to which these terms apply."


class ListingIdentifierInput(BaseModel):
    """A type used for identifying listings using either system-generated IDs or seller-defined SKUs. One of these identifiers must be provided to identify the listing to take action on."""

    listing_id: Optional[str] = Field(alias="listingId", default=None)
    "The unique identifier of an eBay listing that is generated as soon as a listing is successfully created. This ID is permanent throughout the life of a listing and can be used for all subsequent operations on the listing.\n\n**Note**: Either a **listingId** or a **sku** value must be used."
    sku: Optional[str] = None
    "The seller-defined Stock Keeping Unit (SKU) for the product. SKU values are optional for single-variation listings but required for multiple-variation listings. The **sku** value can be used as an alternative to the **listingId** to identify the listing in **Listing API** mutations and queries.\n\n**Note**: Either a **listingId** or a **sku** value must be used.\n\n**Maximum length**: 50 characters"


class ListingItemIdentifierInput(BaseModel):
    """This type is used to identify a specific item to update. An item within a single-SKU listing can be identified with a **listingId** or a **sku** value (if a sku value is defined in the listing). A **sku** value must be used for an item within a multiple-SKU listing."""

    listing_id: Optional[str] = Field(alias="listingId", default=None)
    "The unique identifier for the single-SKU fixed price listing to update.\n\n**Note**: This field cannot be used to identify an item within a multiple-SKU listing, and the **sku** field must be used instead."
    sku: Optional[str] = None
    "The seller-defined Stock Keeping Unit (SKU) for the item to update. This field is required to identify a specific item within a multiple-SKU listing. For a single-SKU listing, either this field (if a SKU is defined in the listing) or the **listingId** can be used to identify the item.\n\n**Format**: Alphanumeric string."


class ListingOptionsInput(BaseModel):
    """This type allows a user to run a mutation in validation mode, which means that the listing object will be validated, but a successful mutation will not create/update/relist a listing."""

    operation_mode: Optional[OperationMode] = Field(
        alias="operationMode", default=OperationMode.EXECUTE
    )
    "This field controls whether a successful mutation will actually create/update a live listing or validation mode can be used where all data is checked and validated, but no new listing is created nor an existing listing updated. If this field is omitted, the mutation will be processed in `EXECUTE` mode. To validate only, this field must be included and set to `VALIDATE`.\n\n**Default**: EXECUTE"


class ListingPreviewsCreationTaskByIdInput(BaseModel):
    """The base type of the **listingPreviewsCreationTaskById** query request, where the **id** value for a listing preview task is passed in."""

    id: str
    "The unique identifier of the listing preview task to retrieve. This **id** value is returned in the **StartListingPreviewsCreation** mutation response.\n\n**Maximum length**: 25 characters"


class ListingShippingLocationInput(BaseModel):
    """This type is used to identify continents, large geographical regions, countries, and special domestic locations where an item can and cannot be shipped to."""

    continent: Optional[ContinentCode] = None
    "This field is used to identify a continent using a predefined set of continent codes. See the [`ContinentCode`] enum type for the full list of supported continent codes."
    country: Optional[CountryAlpha2Code] = None
    "This field is used to identify a country using the **ISO 3166-1 alpha-2** country code standard. See the [`CountryAlpha2Code`] enum type for the full list of supported country codes."
    seller_shipping_region: Optional[SellerShippingRegionCode] = Field(
        alias="sellerShippingRegion", default=None
    )
    "This field is used to identify a large geographical region that is not country or continent, or to identify a special domestic location within a country (e.g. PO_BOX). See the [`SellerShippingRegionCode`] enum for the full list of supported region codes."


class MakeOfferInput(BaseModel):
    """The base request type for the **makeOffer** mutation. This type is used to define the input information needed to create a buyer-initiated offer for an item. This includes the item ID of the item the buyer wishes to make an offer for, as well as the price and quantity of the item. An optional message can also be attached to the offer to help explain or justify it."""

    item_id: str = Field(alias="itemId")
    "The unique identifier of the purchasable item in a single-SKU or multiple-SKU listing for which the offer is being made. This item must support offer negotiations and be available for purchase."
    message: Optional[str] = None
    "An optional message that can be used to explain or justify the offer. This message will be visible to the seller and can help provide context for the proposed price or terms.\n\n**Maximum length**: 250 characters"
    proposed_price: "AmountInput" = Field(alias="proposedPrice")
    "The price being offered for the item. This value must be greater than zero and in the item's listing currency.\n\n**Note**: If the **quantity** of the item is greater than '1', this value represents the price of one unit, not the entire order."
    quantity: Optional[int] = 1
    "The number of items being requested in this offer. This value can not exceed the available quantity of the listing.\n\n**Default**: 1"


class MarkItemCommitmentsPaidInput(BaseModel):
    """This is the base input type for the **markItemCommitmentsPaid** mutation. This mutation allows a seller to mark up to 100 item commitments as paid."""

    item_commitment_ids: list[str] = Field(alias="itemCommitmentIds")
    "This array is used to specify up to 100 item commitment IDs to be marked as paid. Each item commitment ID is delimited with a comma.\n\n**Maximum items**: 100"


class MarkOrdersPaidInput(BaseModel):
    """This base request type for the **markOrdersPaid** mutation that manually marks that payment has been received for an order by an authorized user."""

    order_ids: list[str] = Field(alias="orderIds")
    "Unique ID of the orders which need to be marked as paid.\nCaution: the operation cannot be undone."


class NameValuePairInput(BaseModel):
    """This type is used to express name-value pairs for entities that have one name and one value. An example of an array that uses this type is the **traits** array which define the unique traits of SKUs within a multiple-SKU listing."""

    name: str
    "The name of the entity, such as an aspect name."
    value: str
    "The value of the entity, such as an aspect value."


class NameValuesPairInput(BaseModel):
    """This type is used to express name-value pairs for entities that have one name and one or more values. An example of an array that uses this type are product aspects. Some product aspects can only have one value, but some can support multiple values, which is why this type uses an array for **values**."""

    name: str
    "The name of the entity, such as an aspect name."
    values: list[str]
    "This array may have one or more values that correspond to the entity defined in the **name** field."


class NegotiationHistoryFilters(BaseModel):
    """This type defines the filters for retrieving negotiation history.
    **Defaults when omitted:**
      - Time window: last **90 days** by most-recent activity
      - Recent negotiation status: **ACTIONABLE**
      - Initiator: **BUYER**"""

    active_after: Optional[str] = Field(alias="activeAfter", default=None)
    "This field can be used to return negotiations whose most-recent activity is **on/after** this timestamp. If both `activeAfter` and `activeBefore` are omitted, negotiation history from the last 90 days is returned by default."
    active_before: Optional[str] = Field(alias="activeBefore", default=None)
    "This field can be used to return negotiations whose most-recent activity is **on/before** this timestamp. If both `activeAfter` and `activeBefore` are omitted, negotiation history from the last 90 days is returned by default."
    negotiation_creator_role: Optional[NegotiationCreatorRoleFilter] = Field(
        alias="negotiationCreatorRole", default=NegotiationCreatorRoleFilter.BUYER
    )
    "This field can be used to filter negotiations by who initiated them. This field can be used to control which negotiations are returned based on the role of the participant who started the negotiation:\n- **`BUYER`**: Only buyer-initiated negotiations (Best Offers)\n- **`SELLER`**: Only seller-initiated negotiations (**not currently supported**)\n- **`ALL`**: All supported negotiations regardless of who initiated them\n\n**Default**: `BUYER`"
    pagination: Optional["PageInfoInput"] = None
    "This field can be used to set the pagination parameters for retrieving offer history.\n\n**Minimum value**: 1\n\n**Maximum value**: 200\n\n**Default**: 100"
    status_filter: Optional[NegotiationStatusFilter] = Field(
        alias="statusFilter", default=NegotiationStatusFilter.ACTIONABLE
    )
    "This field can be used to filter negotiations by their current status. Available values:\n- `ACCEPTED`\n- `PENDING`\n- `ACTIONABLE`\n- `DECLINED`\n- `EXPIRED`\n- `COMPLETED`\n- `ALL`\n\n**Default**: 'ACTIONABLE'"


class OrderInquiryFilterInput(BaseModel):
    """This input type represents the filters that can be used when searching for order inquiries."""

    created_between: Optional["DateTimeRangeInput"] = Field(
        alias="createdBetween", default=None
    )
    "Filters the response to only include inquiries in a specified creation date range. This filter defaults to the last 30 days if it is not provided.\n\n**Note**: Only inquiries created within the last 18 months are supported."
    listing_id: Optional[str] = Field(alias="listingId", default=None)
    "Filters the response to only include inquiries with a specific listing ID.\n\n**Note**: If an invalid or ineligible listing ID is provided, the search will return an empty result."
    order_id: Optional[str] = Field(alias="orderId", default=None)
    "Filters the response to only include inquiries with a specific order ID.\n\n**Note**: If an invalid or ineligible order ID is provided (e.g., the order doesn't belong to the requester), the search will return an empty result."
    presets: OrderInquiryFilterPreset = (
        OrderInquiryFilterPreset.AWAITING_ACTION_FROM_SELLER
    )
    "Filters the response by preset filters to narrow down the order inquiries.\n\n**Default**: `AWAITING_SELLER_ACTION`, where immediate action is required by seller"


class OrderInquiryInitialPageInput(BaseModel):
    """This type defines the pagination input for an order inquiry response."""

    filter_: "OrderInquiryFilterInput" = Field(alias="filter")
    "This object can be used to specify optional filters to further narrow down the results.\n\n**Default**: all open order inquiries created in the last 30 days"
    sort: "OrderInquirySortInput"
    "This object can be used to specify sorting options for order inquiries.\n\n**Default**: Sort by `CREATED_AT` in ascending order"


class OrderInquiryInput(BaseModel):
    """This input type is used to retrieve an inquiry by its unique identifier."""

    inquiry_id: str = Field(alias="inquiryId")
    "The unique identifier of the inquiry."


class OrderInquirySortInput(BaseModel):
    """This input specifies how the list of order inquiries should be sorted in the response."""

    sort_field: OrderInquirySortField = Field(
        alias="sortField", default=OrderInquirySortField.CREATED_AT
    )
    "This field specifies how the returned order inquiries are sorted (e.g., `CREATED_AT`). The sorting defaults to `CREATED_AT` if not specified."
    sort_order: SortOrder = Field(alias="sortOrder", default=SortOrder.ASC)
    "This field specifies the sort order of the response: `ASC` for ascending, `DESC` for descending. The sorting defaults to `ASC` if not specified."


class OrderLineItemsByIdsInput(BaseModel):
    """The input type to search for order line items by IDs."""

    line_item_ids: list[str] = Field(alias="lineItemIds")
    "This array is used to specify a list of up to 100 unique identifiers of line items, and the orders associated with these line item IDs will be returned.\n\n**Note**: Each unique line item ID is delimited with a comma."


class OrderReturnFilterInput(BaseModel):
    """This input type specifies filtering and sorting criteria used to narrow down the set of order returns. Filters are combined using a logical **AND**, meaning an item must satisfy every filter you provided to be included."""

    date_range: Optional["DateTimeRangeInput"] = Field(alias="dateRange", default=None)
    "This field specifies the creation date range in which to retrieve order returns. If omitted or sent as null, the query returns using the default value.\n\n**Default**: Calculates and uses the last 30 days"
    presets: OrderReturnFilterPreset = (
        OrderReturnFilterPreset.AWAITING_ACTION_FROM_SELLER
    )
    "This field specifies an enumerated value to retrieve order returns that match preset filters, such as `AWAITING_ACTION_FROM_SELLER`. If omitted, the query filters using the field's default value.\n\n**Default**: AWAITING_ACTION_FROM_SELLER (immediate action is required by seller)"


class OrderReturnInitialPageInput(BaseModel):
    """This input type provides filtering and sorting parameters for the first page of a return query.

    **Note**: The same filters and sort order are also used when returning subsequent pages using cursor-based pagination."""

    filter_: "OrderReturnFilterInput" = Field(alias="filter")
    "This object specifies filtering options for order returns, including the action or status filters (such as `AWAITING_ACTION_FROM_SELLER` or `IN_PROGRESS`) and a date-range filter. If either field is omitted, the query filters using that field's default value.\n\n**Default**: Returns all open returns from the last 30 days that currently require immediate seller action"
    sort: "OrderReturnSortInput"
    "This object specifies sorting options for order returns including the field to sort by such as `REQUESTED_AT`, and the order of the items returned. Ascending sorts by end time from oldest to newest, while descending sorts by end time from newest to oldest.\n\n**Default**: Sort returned order line items by `REQUESTED_AT` in ascending order (`ASC`)"


class OrderReturnInput(BaseModel):
    """This input type defines the payload for the **orderReturn** query which specifies the return ID to return information about a specific return."""

    return_id: str = Field(alias="returnId")
    "The unique identifier of a specific return. Use this ID to specify the information for a specific return."


class OrderReturnSortInput(BaseModel):
    """This input type is used to define the field and sort direction used to order the returned line item results."""

    sort_field: Optional[OrderReturnSortField] = Field(
        alias="sortField", default=OrderReturnSortField.REQUESTED_AT
    )
    "Specifies the field by which the order line item results are sorted.\n\n**Default**: Sorts by the date the return was requested"
    sort_order: Optional[SortOrder] = Field(alias="sortOrder", default=SortOrder.ASC)
    "Specifies the sort direction of the order lines items returned in the result, either:\n* `ASC` ascending (oldest to newest)\n* `DESC` descending (newest to oldest)\n\n**Default**: `ASC`"


class OrdersByIdsInput(BaseModel):
    """This input type defines the payload for the **ordersByIds** query, used to retrieve orders by their unique IDs. Supports requesting 1 to 100 orders per call.

    **Note**: Only non-null order IDs are accepted."""

    order_ids: list[str] = Field(alias="orderIds")
    "A list of one or more unique order IDs to retrieve. This field accepts up to 100 unique order IDs.\n\n**Note**: Each unique order ID in the array should be delimited by a comma."


class OrdersDateRangeInput(BaseModel):
    """This input type filters orders by a specific **dateType** within the specified date-time range."""

    date_time_range: "DateTimeRangeInput" = Field(alias="dateTimeRange")
    "The date-time range to apply to the selected **dateType** value."
    date_type: OrdersDateType = Field(alias="dateType")
    "The type of date to filter, such as `CONFIRMED` or `UPDATED`."


class OrdersFilterInput(BaseModel):
    """This input type defines filters to narrow the orders returned by a search. Two kinds of filters are available:
    - State filters: Determines whether orders in a specific state are included (`true`) or excluded (`false`) from the results.
    - Attribute filters: Determines whether orders are filtered by funding or fulfillment status"""

    fulfilled: Optional[bool] = None
    "Filters orders by fulfillment status:\n- `true`: Include only fulfilled orders.\n- `false`: Include only unfulfilled orders.\n- `null`: Include both fulfilled and unfulfilled orders."
    funded: Optional[bool] = None
    "Filters orders by funding status:\n- `true`: Include only funded orders.\n- `false`: Include only unfunded orders.\n- `null`: Include both funded and unfunded orders."
    include_abandoned: bool = Field(alias="includeAbandoned", default=False)
    "Whether to include abandoned orders.\n\n**Default**: `false`."
    include_cancelled: bool = Field(alias="includeCancelled", default=False)
    "Whether to include canceled orders.\n\n**Default**: `false`."
    include_confirmed: bool = Field(alias="includeConfirmed", default=True)
    "Whether to include confirmed orders.\n\n**Default**: `true`."
    include_placed: bool = Field(alias="includePlaced", default=False)
    "Whether to include orders that have been placed but not yet confirmed.\n\n**Default**: `false`"
    listing_id: Optional[str] = Field(alias="listingId", default=None)
    "This filter restricts results to orders associated with a specific listing ID. When `null`, orders from all listings are included. Use this filter to fetch orders related to a single ID."


class OrdersFirstFilterInput(BaseModel):
    """This input type provides filters for fetching the first page of orders, including the required date range (which includes the type of date) and sorting criteria, and also optional filters."""

    date_range: "OrdersDateRangeInput" = Field(alias="dateRange")
    "The date range within to filter returned orders."
    filter_: "OrdersFilterInput" = Field(
        alias="filter",
        default_factory=lambda: globals()["OrdersFilterInput"].model_validate(
            {
                "includeAbandoned": False,
                "includeCancelled": False,
                "includeConfirmed": True,
                "includePlaced": False,
            }
        ),
    )
    "Optional additional filters to refine the results."
    sort: "OrdersSortInput"
    "This object specifies sorting options for preferences for the returned order list."


class OrdersFirstPageInput(BaseModel):
    """This input type provides filtering and sorting parameters for the first page of an orders query.

    **Note**: The same filters and sort order are also used when returning subsequent pages using cursor-based pagination."""

    filter_: "OrdersFirstFilterInput" = Field(alias="filter")
    "Filters required to fetch the first page of orders."
    max_page_size: int = Field(alias="maxPageSize")
    "The number of orders to return in the first page.\n\n**Minimum value**: 1\n**Maximum value**: 200"


class OrdersInput(BaseModel):
    """This type contains the input for order queries. Provide exactly one field, either `ordersFirstPage` or `ordersPage`, in each request."""

    orders_first_page: Optional["OrdersFirstPageInput"] = Field(
        alias="ordersFirstPage", default=None
    )
    "This field contains parameters for fetching the initial page of results."
    orders_page: Optional["PageInfoInput"] = Field(alias="ordersPage", default=None)
    "This field contains parameters for fetching subsequent pages using a cursor.\n\n**Note**: The **maxPageSize** field in **PageInfoInput** must be between 1 and 100, inclusive."


class OrdersSortInput(BaseModel):
    """This input type specifies how the list of orders should be sorted in the response."""

    sort_field: OrdersSortField = Field(alias="sortField")
    "The field by which to sort the orders (e.g., CONFIRMED_AT)."
    sort_order: SortOrder = Field(alias="sortOrder")
    "The direction of sorting: ASC for ascending, DESC for descending."


class PageInfoInput(BaseModel):
    """This input type is used to provide pagination parameters. These parameters control the number of results returned and navigate through paginated data."""

    max_page_size: int = Field(alias="maxPageSize")
    "The maximum number of items to return per page. Used to limit the size of result sets."
    page_cursor: Optional[str] = Field(alias="pageCursor", default=None)
    "The cursor string for pagination, used to fetch the next or previous page of results."


class PaginationInput(BaseModel):
    """This input type controls the maximum number of listings to be displayed on each page data, as well as the page number of the page of data currently being viewed."""

    max_page_size: Optional[int] = Field(alias="maxPageSize", default=None)
    "This integer value specifies the maximum number of entries to return in a single page of data. This value, along with the number of entries that match the input criteria, determines the total number of pages of data that is being returned.\n\n**Note**: This field should only be used/included in the initial pagination query."
    page_cursor: Optional[str] = Field(alias="pageCursor", default=None)
    "Specifies the page number of the page of data to be displayed. This value is a positive integer equal to, or less than, the total number of pages of data returned by the initial request. For example, if 75 pages of data are available for display following the original query, to view data on page 18, enter `18` for this field.\n\n**Note**: This field should not used/included in the initial pagination query."
    page_index: Optional[int] = Field(alias="pageIndex", default=None)
    "This field is the integer value corresponding to the numeric string specified by `pageCursor`. `pageIndex` should always be provided with `pageCursor`.\n\n**Note**: This field should not used/included in the initial pagination query.\n\nRefers to a page of data within the collection of data implied by pageCursor. `pageIndex` should always be provided with pageCursor, and like pageCursor should not be provided in an initial pagination query."


class PickupLogisticsOptionInput(BaseModel):
    """This type is used to add or modify one pickup logistics option that is provided by the seller."""

    cost: "AmountInput"
    "This object is used to specify the cost (if any) to pick up the order if the pickup option specified in the corresponding **displayName** field is used. If the pickup option is free to the buyer, This object must still be inclued with the value set to '0.0'.\n\n**Note**: The default currency of the eBay listing marketplace should be used."
    display_name: str = Field(alias="displayName")
    "The display name of the logistics option.\n\n**Maximum length**: 100 characters"


class PostalCodeInput(BaseModel):
    """This input type is used to configure postal code display preferences. This input allows clients to specify how postal codes should be displayed, with support for data masking based on user privileges and access levels.

    **Default**: `DISPLAY`

    **Note**: Postal code visibility may be restricted based on the requesting user's data access level and relationship to the data owner."""

    type_: Optional[str] = Field(alias="type", default="DISPLAY")
    'This field specifies how postal codes are displayed.\n\nSupported Values are:\n- `"DISPLAY"`: Display the postal code when a user has appropriate access level.\n\n**Default value**: `"DISPLAY"`\n**Maximum length**: 50 characters\n\n**Data Privacy Notes**:\n- Postal codes may be masked or omitted if the requesting user lacks sufficient privileges to view this sensitive location data.'


class ProcessOrderInquiryRefundInput(BaseModel):
    """The input type for issuing a full refund on an inquiry."""

    inquiry_id: str = Field(alias="inquiryId")
    "The unique identifier of the inquiry for which the refund is being issued. This must reference a valid and refundable inquiry."


class ProcessReturnRefundInput(BaseModel):
    """This input type defines the payload for the **processReturnRefund** mutation which is used to process refund for a return based on the refund policy for the return. If the returned item is used, altered, or damaged, eligible sellers may withhold an amount from the buyer's refund to cover loss in value."""

    return_id: str = Field(alias="returnId")
    "The unique identifier of the Return for which the refund is being issued. This must be a valid return request that the user has permission to access."
    return_line_item_refund_withholdings: Optional[
        list["ReturnLineItemRefundWithholdInput"]
    ] = Field(alias="returnLineItemRefundWithholdings", default=None)
    "Use this field to specify the line-item level refund withholds for the return, including the withholding percentage and shipping cost. This field is optional. If not provided, the refund will be issued according to the return's refund policy."


class ProposeKeepItemWithPartialRefundInput(BaseModel):
    """This input type defines the payload for the **proposeKeepItemWithPartialRefund** mutation. This type contains fields to offer a partial refund for the buyer to keep the item on an existing return, including the shipping disposition."""

    keep_item_partial_refund_terms: list["KeepItemPartialRefundTermInput"] = Field(
        alias="keepItemPartialRefundTerms"
    )
    "An array of one or more item-level partial-refund terms included in the offer. Each term applies to a specific return line item."
    return_id: str = Field(alias="returnId")
    "The unique identifier of the Return for which the keep-item-with-partial-refund offer is being proposed (target the return). This must be a valid return ID that the user has permission to access."


class ProvideRmaNumberInput(BaseModel):
    """This input type defines the payload for the **provideRmaNumber** mutation which is used to provide the return merchandise account number for the return."""

    return_id: str = Field(alias="returnId")
    "The unique identifier of the Return for which the return merchandise account number is being provided. This must be a valid return ID that the user has permission to access."
    rma_number: Optional[str] = Field(alias="rmaNumber", default=None)
    "The human-readable string containing return merchandise authorization (RMA) number that needs to be included in the return package slip.\n\n**Maximum length**: 100 characters"
    rma_requirement_waived: bool = Field(alias="rmaRequirementWaived", default=False)
    "If `true`, the seller has waived the Return merchandise authorization (RMA) number requirement for this return (the return can be processed without providing an RMA number). This setting overrides the account-level RMA preference."


class ProvideShipmentInfoForItemNotReceivedInquiryInput(BaseModel):
    """The input type for providing information on an Item Not Received (INR) inquiry. This type is used to respond to an open information request with tracking-related details. Common causes include missing required fields, unsupported carrier codes, or invalid tracking number formats."""

    inquiry_id: str = Field(alias="inquiryId")
    "The unique identifier of the inquiry for which information is being provided. This field must reference a valid inquiry accessible to the user."
    trackings: list["InquiryShipmentTrackingInput"]
    "This array returns order inquiry tracking information for which shipment information is being provided."


class PurchaseQuoteDateRangeInput(BaseModel):
    """This type is used when the **dateRange** filter is used in a **purchaseQuotes** query. A starting and ending time sets the date range, and all purchase quotes either created or updated within this time range are retrieved."""

    date_time_range: Optional["DateTimeRangeInput"] = Field(
        alias="dateTimeRange", default=None
    )
    "This object is used to set the time range. All purchase quotes either created or updated within this time range are retrieved."
    date_type: PurchaseQuoteDateType = Field(alias="dateType")
    "The enumeration value here controls whether retrieved purchase quotes are purchase quotes that were created within this date range or updated within this date range. The supported values are:\n- CREATED\n- UPDATED"


class PurchaseQuoteFilterInput(BaseModel):
    """This input type includes the filters that can be used for a **purchaseQuotes** query. The **listingId** field can be used to retrieve purchase quote(s) for a specific listing, or one or more of the boolean fields can be used to retrieve purchase quotes in certain states.

    **Note**: The default value for the **includeActive** boolean field is 'true', but the default value for all other boolean fields is 'false'."""

    include_active: bool = Field(alias="includeActive", default=True)
    "Include this field and set to 'true' (or omit field) to include active purchase quotes in the output, or set to 'false' to exclude active purchase quotes.\n\n**Default**: true"
    include_cancelled: bool = Field(alias="includeCancelled", default=False)
    "Include this field and set to 'true' to include cancelled purchase quotes in the output, or set to 'false' (or omit field) to exclude cancelled purchase quotes.\n\n**Default**: false"
    include_completed: bool = Field(alias="includeCompleted", default=False)
    "Include this field and set to 'true' to include completed purchase quotes in the output, or set to 'false' (or omit field) to exclude completed purchase quotes.\n\n**Default**: false"
    include_invalid: bool = Field(alias="includeInvalid", default=False)
    "Include this field and set to 'true' to include invalid purchase quotes in the output, or set to 'false' (or omit field) to exclude invalid purchase quotes.\n\n**Default**: false"
    include_locked: bool = Field(alias="includeLocked", default=False)
    "Include this field and set to 'true' to include locked purchase quotes in the output, or set to 'false' (or omit field) to exclude locked purchase quotes.\n\n**Default**: false"
    include_requested: bool = Field(alias="includeRequested", default=False)
    "Include this field and set to 'true' to include purchase quotes that have been requested by the buyer in the output, or set to 'false' (or omit field) to exclude purchase quotes that have been requested by the buyer.\n\n**Default**: false"
    listing_id: Optional[str] = Field(alias="listingId", default=None)
    "Use this field to restrict results to purchase quotes that are associated with a specific eBay listing."


class PurchaseQuoteFirstFilterInput(BaseModel):
    """This type is used to provide one or more filters for the query, including a **listingId** filter, a date range filter, and filters based on states. Sort parameters are also available."""

    date_range: "PurchaseQuoteDateRangeInput" = Field(alias="dateRange")
    "This object is used to set a date range filter. Only purchase quotes created or updated within this date range are returned."
    filter_: "PurchaseQuoteFilterInput" = Field(
        alias="filter",
        default_factory=lambda: globals()["PurchaseQuoteFilterInput"].model_validate(
            {
                "includeActive": True,
                "includeCancelled": False,
                "includeCompleted": False,
                "includeInvalid": False,
                "includeLocked": False,
                "includeRequested": False,
            }
        ),
    )
    "This object includes the filters that can be used for a **purchaseQuotes** query. The **listingId** field can be used to retrieve purchase quote(s) involving a specific listing, or one or more of the boolean fields can be used to retrieve purchase quotes in certain states.\n\n**Note**: The default value for the **includeActive** boolean field is 'true', but the default value for all other boolean fields is 'false'."
    sort: "PurchaseQuoteSortInput"
    "This object is used to control how purchase quotes are sorted in the query response."


class PurchaseQuoteItemInput(BaseModel):
    """This input type is used to represent a single item commitment in a purchase quote."""

    item_commitment_id: str = Field(alias="itemCommitmentId")
    "The unique identifier of an item commitment. Each purchase quote must contain two or more item commitments that share the same buyer and seller."


class PurchaseQuoteLineItemsByIdsInput(BaseModel):
    """This input type is used to identify one or more purchase quote line items to retrieve in a **purchaseQuoteLineItemsByIds** query."""

    purchase_quote_line_item_id: list[str] = Field(alias="purchaseQuoteLineItemId")
    "This array is used to provide from 1 up to 100 purchase quote line item identifiers when using a *purchaseQuoteLineItemsByIds** query. A comma is used as a delimiter for each purchase quote line item identifier."


class PurchaseQuoteLogisticsOptionInput(BaseModel):
    """This type is used to add or modify available shipping or pickup logistics options provided by the seller.

    **Note**: Only one of the containers in this type can be used per request. If they are both used, an error will occur."""

    pickup: Optional[list["PickupLogisticsOptionInput"]] = None
    "This array is used to update the pickup options and costs that are available to the buyer for order pickup. All available pickup options and costs must be supplied in this array and not just new pickup options or existing pickup options where the cost is being modified.\n\n**Note**: If this array is being used, the **shipping** array cannot be used or an error will occur."
    shipping: Optional[list["ShippingLogisticsOptionInput"]] = None
    "This array is used to update the shipping service options and costs that are available to the buyer for order shipment. All available shipping service options and costs must be supplied in this array and not just new shipping service options or existing shipping service options where the cost is being modified.\n\n**Note**: If this array is being used, the **pickup** array cannot be used or an error will occur."


class PurchaseQuotesByIdsInput(BaseModel):
    """This input type is used to identify one or more purchase quotes to retrieve in a **purchaseQuoteByIds** query."""

    purchase_quote_ids: list[str] = Field(alias="purchaseQuoteIds")
    "This array is used to provide from 1 up to 100 purchase quote identifiers when using a *purchaseQuoteByIds** query. A comma is used as a delimiter for each purchase quote identifier."


class PurchaseQuotesFirstPageInput(BaseModel):
    """This type is used in a **sellerPurchaseQuotes** or **buyerPurchaseQuotes** query to provide one or more filters and to control the amount of purchase quotes that are returned per page of results."""

    filter_: "PurchaseQuoteFirstFilterInput" = Field(alias="filter")
    "This object is used to provide one or more filters for the query, including a **listingId** filter, a date range filter, and filters based on states. Sort parameters are also available."
    max_page_size: int = Field(alias="maxPageSize")
    "This field is used to control the amount of purchase quotes that are returned per page of results. If this field is not used, up to 200 purchase quotes are returned per page.\n\n**Minimum value**: 1\n**Maximum value**: 200"


class PurchaseQuotesInput(BaseModel):
    """This input type is used when retrieving purchase quotes for an authenticated seller or buyer. The **purchaseQuotesFirstPage** container is used for an initial search of purchase quotes, and includes parameters to retrieve purchase quotes in specific states and/or from a specific listing, as well as a field to control the number of purchase quotes retrieved per page of results. The **purchaseQuotesPage** container is used for a subsequent search of purchase quotes, and allows the user to retrieve the next or previous page of results if the query produced multiple pages of results.

    **Note**: Either the **purchaseQuotesFirstPage** container or the **purchaseQuotesPage** container may be used, but not both."""

    purchase_quotes_first_page: Optional["PurchaseQuotesFirstPageInput"] = Field(
        alias="purchaseQuotesFirstPage", default=None
    )
    "This object is used for the initial query of purchase quotes, and includes parameters to retrieve purchase quotes in specific states and/or from a specific listing, as well as a field to control the number of purchase quotes retrieved per page of results."
    purchase_quotes_page: Optional["PageInfoInput"] = Field(
        alias="purchaseQuotesPage", default=None
    )
    "This object is used for a subsequent search of purchase quotes, and allows the user to retrieve the next or previous page of results if the query produced multiple pages of results."


class PurchaseQuoteSortInput(BaseModel):
    """This type is used to control how purchase quotes are sorted in the query response."""

    sort_field: PurchaseQuoteSortField = Field(alias="sortField")
    "The enumeration value here controls whether purchase quotes are sorted according to creation date or last update action. The supported values are:\n- CREATED_AT\n- UPDATED_AT\n\n**Default**: CREATED_AT"
    sort_order: SortOrder = Field(alias="sortOrder")
    "The enumeration value here controls whether purchase quotes are sorted in descending (most recent first) or ascending order. The supported values are:\n- DESC\n- ASC\n\n**Default**: DESC"


class PurchaseQuoteTotalsInput(BaseModel):
    """This type is used to add or modify handling charges and/or a shipping discount for a purchase quote."""

    additional_charge: Optional["AmountInput"] = Field(
        alias="additionalCharge", default=None
    )
    "This object is used if the seller is adding or modifying additional charges for handling/processing fees for the purchase quote. The amount entered will increase the total cost for the purchase quote by this amount.\n\n**Note**: The default currency of the eBay listing marketplace should be used."
    shipping_discount: Optional["AmountInput"] = Field(
        alias="shippingDiscount", default=None
    )
    "This object is used if the seller agrees to offer a new shipping discount to the buyer for the purchase quote or to adjust an existing shipping discount for the purchase quote. The amount entered will reduce the cumulative shipping cost for all item commitments in the purchase quote by this amount.\n\n**Note**: Any shipping discount applied at the purchase quote level will override any shipping discounts applied at the item commitment level.\n\n**Note**: This shipping discount must be equal to or less than the the cost for the cheapest available shipping option.\n\n**Note**: The default currency of the eBay listing marketplace should be used."


class RecordReturnLabelSentOfflineInput(BaseModel):
    """This input type defines the payload for the **recordReturnLabelSentOffline** mutation used to record the return label as sent for the return. Sellers or eBay partners use this mutation to indicate that they have sent the return label to the buyer."""

    offline_return_label_channel: OfflineReturnLabelChannelInput = Field(
        alias="offlineReturnLabelChannel"
    )
    "returnLabelProvisionOfflineChannel is used to provide the channel through which the return label was provided to the buyer."
    return_id: str = Field(alias="returnId")
    "The unique identifier of the return request for which the return label is being marked as sent. This must be a valid return ID that the user has permission to access."
    trackings: Optional[list["ReturnLabelTrackingInput"]] = None
    "This field is used to provide carrier and tracking information for the return shipment label that has been sent. This is optional and if not provided indicates that the return label has been sent for untracked shipping carriers."


class RecordReturnReceivedInput(BaseModel):
    """This input type defines the payload for the **recordReturnReceived** mutation which manually marks a return as received. It enables sellers and eBay partners to confirm receipt of the returned item from the buyer, typically for non-trackable returns."""

    return_id: str = Field(alias="returnId")
    "The unique identifier of the Return which is being marked as received."


class RelistListingAuctionPriceInput(BaseModel):
    """This type is used to add or modify auction-specific pricing settings for auction listings."""

    reserve_price: Optional[str] = Field(alias="reservePrice", default=None)
    "This field is used to set the lowest price at which the seller is willing to sell an auction listing. A small fee is charged to use this feature. If the **reservePrice** field value is not met or surpassed during bidding, the auction will end without a winning bidder. This price must be higher than the **startingBidPrice**. The price will be in the default currency for the marketplace for this listing. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format.\n\n**Note**: The **reservePrice** value for an ended auction listing may retain that value. Regardless if the **reservePrice** value is retained or not, it is a good idea for the seller to evaluate the price and make an update if desired."
    starting_bid_price: Optional[str] = Field(alias="startingBidPrice", default=None)
    "This field is mandatory for auction listings and sets the starting bid amount. The first bid must meet or exceed this value or it will be rejected. The price will be in the default currency for the marketplace for this listing. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format.\n\n**Note**: The **startingBidPrice** value for an ended auction listing should retain that value. Regardless if the **startingBidPrice** value is retained or not, it is a good idea for the seller to evaluate the price and make an update if desired."


class RelistListingBestOfferTermsInput(BaseModel):
    """This type is used to make changes to **Best Offer** settings, including enabling or disabling the Best Offer feature, or to add, modify, or remove the auto-accept and auto-reject thresholds."""

    auto_accept_threshold: Optional[str] = Field(
        alias="autoAcceptThreshold", default=None
    )
    "Include this field to set, modify, or remove the auto-accept threshold price. Best Offers will be automatically accepted by the seller if they meet or exceed the price. For this field to have an effect, the listing category must support the Best Offer auto-accept feature and the corresponding **bestOfferEnabled** field must be included and set to `true`.\n\n**Note**: To remove the auto-accept threshold price if one is set up for the listing, included this field and use an empty or null value."
    auto_decline_threshold: Optional[str] = Field(
        alias="autoDeclineThreshold", default=None
    )
    "Include this field to set, modify, or remove the auto-decline threshold price. Best Offers will be automatically declined by the seller if the price is at or below this value. For this field to have an effect, the listing category must support the Best Offer auto-decline feature and the corresponding **bestOfferEnabled** field must be included and set to `true`.\n\n**Note**: To remove the auto-decline threshold price if one is set up for the listing, included this field and use an empty or null value."
    best_offer_enabled: Optional[bool] = Field(alias="bestOfferEnabled", default=None)
    "This field is used to enable or disable the Best Offer feature for a fixed-price or auction listing. If set to `true`, the Best Offer feature is enabled, allowing potential buyers to make offers on the item. If set to `false` the Best Offer feature is disabled.\n\n**Note**: For auction listings, the Buy It Now and Best Offer features cannot be used simultaneously.\n\n**Note**: If Best Offer is enabled for an auction listing, it is automatically disabled as soon as the listing receives a qualifying bid, and any pending offers or counteroffers are invalidated."


class RelistListingBusinessEntityAddressInput(BaseModel):
    """This type is used to add or modify the street address for a business entity such as the product manufacturer or responsible person."""

    address_line_1: Optional[str] = Field(alias="addressLine1", default=None)
    "This field adds or modifies the first line of the entity's street address.\n\n**Maximum length**: 180 characters"
    address_line_2: Optional[str] = Field(alias="addressLine2", default=None)
    "This field adds or modifies the second line of the entity's street address. This field is not always used, but can be used for secondary address information such as 'Suite Number' or 'Apt Number'.\n\n**Maximum length**: 180 characters"
    city: Optional[str] = None
    "This field adds or modifies the city of the entity's street address.\n\n**Maximum length**: 64 characters"
    country: Optional[CountryAlpha2Code] = None
    "The two letter ISO 3166-1 standard abbreviation of the country of the entity's address."
    postal_code: Optional[str] = Field(alias="postalCode", default=None)
    "This field adds or modifies the postal code of the entity's street address.\n\n**Maximum length**: 9 characters"
    state_or_province: Optional[str] = Field(alias="stateOrProvince", default=None)
    "This field adds or modifies the state or province of the entity's street address.\n\n**Maximum length**: 64 characters"


class RelistListingBusinessEntityContactInput(BaseModel):
    """This type is used to add or modify the phone number, email address, and/or the Contact/Support page URL for the product manufacturer or responsible person. At least one of the three fields in this type must be specified for a product manufacturer or responsible person."""

    contact_url: Optional[str] = Field(alias="contactUrl", default=None)
    "This field is used to specify the entity's URL for their online Contact Us/Support page.\n\n**Maximum length**: 250 characters"
    email: Optional[str] = None
    "This field is used to add or modify the entity's email address.\n\n**Maximum length**: 180 characters"
    phone: Optional[str] = None
    "This field is used to add or modify the entity's phone number.\n\n**Maximum length**: 64 characters"


class RelistListingBuyerRestrictionsInput(BaseModel):
    """This type is used to disable or enable a seller's account-level buyer restrictions and/or set or modify a quantity limit per buyer threshold for a multiple-quantity, fixed price listing."""

    disable_buyer_restrictions: Optional[bool] = Field(
        alias="disableBuyerRestrictions", default=None
    )
    "This field can be included and set to `true` if the seller wishes to disable all buyer restrictions (that are set in the seller's account) for the listing, or set to `false` if the seller wishes to have all account-level buyer restrictions to apply to the listing."
    quantity_limit_per_buyer: Optional[int] = Field(
        alias="quantityLimitPerBuyer", default=None
    )
    "This field is used to set or modify the maximum quantity of items that a single buyer may purchase during the duration of a fixed price listing (single or multiple-variation). The buyer is blocked from the purchase if that buyer is attempting to purchase a quantity of items that will exceed this value. Previous purchases made by the buyer are taken into account. For example, if **quantityLimitPerBuyer** is set to `5` for a listing, and *Buyer1* purchases a quantity of three in a previous sale, *Buyer1* is only allowed to purchase an additional quantity of two in subsequent orders on the same listing."


class RelistListingCharityInput(BaseModel):
    """This type is used if the seller wishes to make the listing a charitable listing, or if a charity is already set up, it is used to change the charitable organization and/or the donation percentage per sale."""

    charity_organization_id: Optional[str] = Field(
        alias="charityOrganizationId", default=None
    )
    "The unique identifier of the non-profit organization that will benefit from the sale of the item. The [Charity API](https://developer.ebay.com/api-docs/commerce/charity/resources/methods) can be used to retrieve the numeric identifiers for the charities and to find out more about the organization."
    donation_percentage: Optional[int] = Field(alias="donationPercentage", default=None)
    "This field sets the percentage of the purchase price that the seller chooses to donate to the selected non-profit organization for each sale generated by the listing. An integer value is used here with supported values ranging from 10 to 100. Within this range, only increments of 5 can be used, so 15, 20, 25, etc.\n\n**Minimum value**: 10\n**Maximum value**: 100"


class RelistListingCountryPolicyInput(BaseModel):
    """This type is used to add or modify one or more country-specific product compliance or takeback policies. Up to 6 product compliance policies may be set per country, but only 1 takeback policy may be set per country."""

    country: CountryAlpha2Code
    "The two-letter ISO 3166-1 standard abbreviation for a country that hosts an eBay marketplace, a marketplace to which the corresponding policy or policies apply. The supported values are `GB`, `DE`, `FR`, `IT`, and `ES`."
    policy_ids: list[str] = Field(alias="policyIds")
    "This array is used to set or modify one or more country-specific product compliance policy ID values or one takeback policy ID value that will apply to the corresponding country. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used to retrieve all policies defined for a seller's account.\n\n**Note**: All country-specific product policies that the seller would like to apply to the corresponding country in the listing must be included in this array, and not just the new policies being added. There can only be one takeback policy per country, so there will only be just one takeback policy ID in this array."


class RelistListingCustomPoliciesInput(BaseModel):
    """This type is used to add or modify global or country-specific product compliance and/or takeback policies for a listing."""

    product_compliance_policy_ids: Optional[list[str]] = Field(
        alias="productCompliancePolicyIds", default=None
    )
    "This array is used to add or modify the global product compliance policies that will be used for the listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all product compliance policies defined for a seller's account. The product compliance policies set with this array will apply to all countries where the seller operates. Product compliance policies provide buyers with important information and disclosures about products. Country-specific policies should be set with the **regionalProductCompliancePolicies** object instead.\n\n\n**Maximum number of product compliance policies allowed per listing**: 6"
    regional_product_compliance_policies: Optional[
        "RelistListingRegionalProductCompliancePoliciesInput"
    ] = Field(alias="regionalProductCompliancePolicies", default=None)
    "This object is used add or modify the country-specific product compliance policies that will be used for the listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all product compliance policies defined for a seller's account. Product compliance policies provide buyers with important information and disclosures about products. Country-specific policies may be needed where countries might have special legal/regulatory requirements. For example, if you sell batteries in a country requiring disclosures that apply only to that country, a country-specific product compliance policy could contain this information. If country-specific policies are not needed, use the **productCompliancePolicyIds** array instead.\n\n**Maximum number of product compliance policies allowed per marketplace**: 6 (with supported countries being GB, DE, FR, IT, and ES)\n**Maximum number of product compliance policies allowed per listing**: 30 (6 per country)"
    regional_takeback_policies: Optional[
        "RelistListingRegionalTakebackPoliciesInput"
    ] = Field(alias="regionalTakebackPolicies", default=None)
    "This object is used to add or modify one or more country-specific takeback policies that will be used for a listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all takeback policies defined for a seller's account. The law in some countries may require sellers to take back a used product when the buyer buys a new product but wishes to dispose of it. Each country may only have one specific takeback policy. If a country-specific takeback policy is not needed, one global takeback policy is set with the **takebackPolicyId** field.\n\n**Maximum number of takeback policies allowed per marketplace**: 1 (with supported countries being GB, DE, FR, IT, and ES)\n**Maximum number of takeback policies allowed per listing**: 5 (1 per country)"
    takeback_policy_id: Optional[str] = Field(alias="takebackPolicyId", default=None)
    "This field is used to add, change, or remove the global takeback policy to use for the listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all takeback policies defined for a seller's account. The takeback policy set with this field will apply to all countries where the seller operates. Country-specific policies should be set with **regionalTakebackPolicies** object instead.\n\n**Note**: To remove a global takeback policy, include this field and set its value as empty or null."


class RelistListingEnergyEfficiencyLabelInput(BaseModel):
    """This type is used to add or modify Energy Efficiency Label related information for such categories as appliances, smart phones, and tablets. Note that these three category types will also need Rating and Range product aspects. See the [Energy efficiency information](https://developer.ebay.com/api-docs/sell/static/inventory/energy-efficiency.html) topic for more information."""

    image_description: Optional[str] = Field(alias="imageDescription", default=None)
    "This field is used to add or modify a brief text-based summary of the information included on the Energy Efficiency Label for a product. The description should be concise and informative, providing key details about the energy efficiency of the product. If this field is provided, the **imageUrl** must also be provided.\n\n**Note**: If this field is included, the text in this field will overwrite the text in the current image description if it exists for the listing.\n\n**Maximum length**: 280 characters"
    image_url: Optional[str] = Field(alias="imageUrl", default=None)
    "This field is used to add or modify the URL to the Energy Efficiency Label image that is applicable to a product. This field is required if an Energy Efficiency Label is provided, and the URL provided must be an eBay Picture Services (EPS) URL using 'https'. The image resource of the **Media API** can be used to upload images to eBay.\n\n**Maximum length**: 200 characters"
    product_information_sheet_url: Optional[str] = Field(
        alias="productInformationSheetUrl", default=None
    )
    "The URL to the Product Information Sheet image that is applicable to a product. This field is required if an Energy Efficiency Label is provided, and the URL provided must be an eBay Picture Services (EPS) URL using 'https'. The image resource of the **Media API** can be used to upload images to eBay.\n\n**Maximum length**: 200 characters"


class RelistListingExtendedProducerResponsibilityInput(BaseModel):
    """This type is used to add or modify an eco-participation fee for item(s) in a listing. An eco-participation fee is a mandatory charge designed to fund the recycling and proper disposal of certain products at the end of their lifecycle. Eco-participation fees are one part of the Extended Producer Responsibility regulation enforced in EU countries."""

    eco_participation_fee: str = Field(alias="ecoParticipationFee")
    "This is the fee paid for new items to the eco-organization (for example, *eco-organisme* in France). It is a contribution to the financing of the disposal of the item responsibly. In a multiple-SKU listing, this fee should be specified at the variation level and not in this field. The [getExtendedProducerResponsibilityPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getExtendedProducerResponsibilityPolicies) method can be used to see if a leaf category supports, requires, or recommends eco-participation fees at the listing or variation level."


class RelistListingFulfillmentTermsInput(BaseModel):
    """This type is used to modify details on how the item will be delivered to the buyer. The data in this type includes available shipping services, ship-to and excluded shipping locations, shipping costs, package details, and more."""

    digital_delivery_supported: Optional[bool] = Field(
        alias="digitalDeliverySupported", default=None
    )
    "This field should be included if the seller wishes to enable or disable digital delivery of an item. A digital delivery item is an item that can be downloaded via a link or delivered to the buyer via email. The  [getListingTypePolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getListingTypePolicies) method can be used to see if a leaf category supports digital delivery."
    global_shipping_supported: Optional[bool] = Field(
        alias="globalShippingSupported", default=None
    )
    "This field is deprecated along with eBay's Global Shipping Program (GSP) and should not be used. The eBay International Shipping (eIS) program has replaced GSP as eBay's intermediated international shipping program. eIS is an account-level setting that is available to eligible sellers on the eBay US, UK, Germany, and Canada marketplaces. If the seller's account is opted into this feature, no boolean flag needs to be set in the listing or in the shipping business policy. eIS will automatically be a shipping option if that seller ships internationally."
    package_specifications: Optional[
        "RelistListingShippingPackageSpecificationsInput"
    ] = Field(alias="packageSpecifications", default=None)
    "This object is used to add or modify information about the shipping package that will be used to ship the item, and includes package type, weight, and dimensions. Package weight is required when calculated shipping is used, and shipping services generally have dimension and weight restrictions."
    shipping_terms: Optional["RelistListingShippingTermsInput"] = Field(
        alias="shippingTerms", default=None
    )
    "This object is used to modify information about where the item can be shipped, the shipping cost type, the shipping services offered, the handling time, applicable shipping discounts, and more."


class RelistListingGlobalProductIdentifiersInput(BaseModel):
    """This type is used to provide a Global Trade Item Number (GTIN) for the item. GTIN is a globally unique identifier for trade items used by companies to identify products. GTINs include UPCs, EANs, and ISBNs. Optionally, eBay will search for a catalog product against a provided GTIN if the **includeEbayProductDetails** field is included and set to `true`. If a matching eBay catalog product is found, the listing will automatically pick up product details of that catalog product, including product title, product description, product aspects, and stock photo(s)."""

    ean: Optional[str] = None
    "This field is used to supply a European Article Number (EAN) for a product. It is a 13-digit barcode standard used internationally for retail product identification. Also known as International Article Number. Some leaf categories may require an EAN, and you can use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see if a leaf category supports or requires this GTIN type. If you wish to search for an eBay catalog product based on this EAN, include the **includeEbayProductDetails** field and set its value to true.\n\n**Maximum length**: 13 characters"
    isbn: Optional[str] = None
    "This field is used to supply an International Standard Book Number (ISBN) for a product. It is a unique identifier for books and book-like products. Can be 10 digits (older format) or 13 digits (current format). Some leaf categories may require an ISBN, and you can use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see if a leaf category supports or requires this GTIN type. If you wish to search for an eBay catalog product based on this ISBN, include the **includeEbayProductDetails** field and set its value to true.\n\n**Maximum length**: 13 characters"
    upc: Optional[str] = None
    "This field is used to supply a Universal Product Code (UPC) for a product. It is a 12-digit barcode standard used primarily in North America for retail product identification. Some leaf categories may require a UPC, and you can use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see if a leaf category supports or requires this GTIN type. If you wish to search for an eBay catalog product based on this UPC, include the **includeEbayProductDetails** field and set its value to `true`.\n\n**Maximum length**: 12 characters"


class RelistListingHazardousMaterialInput(BaseModel):
    """This type is used to add or modify hazardous material related information about a product, including pictograms and statements. The [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method can be used to see which leaf categories require or recommend hazardous material information."""

    additional_information: Optional[str] = Field(
        alias="additionalInformation", default=None
    )
    "This field is used by the seller to add or modify component information for the listing. For example, component information can provide the specific material of Hazmat concern.\n\n**Note**: If this field is included, the text in this field will overwrite the current additional info text if it exists for the listing.\n\n**Maximum length**: 120 characters"
    pictogram_codes: Optional[list[str]] = Field(alias="pictogramCodes", default=None)
    "This array is used to add or modify one to four pictogram codes that represent the possible hazard(s) that a product poses. The pictograms that are stated on the product's Safety Data Sheet should be used. Use the [getHazardousMaterialsLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getHazardousMaterialsLabels) method to retrieve the codes that can be passed into this array. The pictogram(s) that the code(s) represent will be painted on the created listing.\n\n**Note**: All pictogram codes that the seller wishes to associate with the listing should be included in this array, and not just the new ones that are being added.\n\n**Maximum number of pictogram codes allowed**: 4 pictograms"
    signal_word_code: Optional[str] = Field(alias="signalWordCode", default=None)
    "This field is used to add or modify the hazardous material signal word for the product. Use the [getHazardousMaterialsLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getHazardousMaterialsLabels) method to retrieve the strings that can be passed into this array."
    statement_codes: Optional[list[str]] = Field(alias="statementCodes", default=None)
    "This array is used to add or modify one to eight hazardous statement codes that are applicable to the product. These codes map to actual hazardous statement text. Use the [getHazardousMaterialsLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getHazardousMaterialsLabels) method to retrieve the statement codes that can be passed into this array. The hazardous statements that the code(s) represent will be painted on the created listing.\n\n**Note**: All statement codes that the seller wishes to associate with the listing should be included in this array, and not just the new ones that are being added.\n\n**Maximum number of statement codes allowed**: 8 statements"


class RelistListingInput(BaseModel):
    """The base request type for the **relistListing** mutation. This type is used to provide product details, eBay listing terms, and price and quantity information for each item that will be available for sale in the new listing. This **relistListing** mutation is used to relist a recently ended listing, and the seller has the option to relist with all of the same data and settings, or the seller can also choose to make updates. For multiple-SKU listings, the **listingVariations** object will be used to add or modify variation information for a multiple-SKU listing."""

    idempotency_key: Optional[str] = Field(alias="idempotencyKey", default=None)
    "This field allows the user to provide a client-side idempotency key to help avoid duplicate listings when a **relistListing** mutation is retried after a system failure. It must be 32 characters long, contain only hexadecimal characters (0–9 and A–F), and be unique for the seller across all eBay marketplaces.\n\n**Note**: The **idempotencyKey** value, if set for the ended listing, does not carry over to the relisted listing. To use this field for the relist request, provide a new value."
    inventory_tracking_by_sku: Optional[bool] = Field(
        alias="inventoryTrackingBySku", default=None
    )
    "This boolean indicates whether the listing is tracked by SKU.\n- If `true`, the SKU is used for inventory tracking and can be used in place of the eBay Item ID in other API calls that support SKU as an input field. The SKU must be unique across active listings and cannot be reused until the existing listing has ended.\n- If `false`, the listing is tracked by eBay Item ID, even when a SKU is provided. This allows the same SKU to be used for multiple listings.\n- If omitted, the inventory tracking setting from the ended listing is preserved."
    listing_identifier: "ListingIdentifierInput" = Field(alias="listingIdentifier")
    "This object is used to identify the listing to be relisted. The listing can either be identified with the **listingId** or the SKU value if defined in the ended listing."
    listing_items: Optional["RelistListingItemsInput"] = Field(
        alias="listingItems", default=None
    )
    "An array of one or more purchasable items. A single-SKU listing will only have one item object, while a multiple-SKU listing will have numerous item objects. Each item object will have price, quantity, and global product identifiers if applicable. Item objects within multiple-SKU listings will show unique traits that differentiate them from the rest of the variations within the listing.\n\n**Note**: A SKU value is optional for a single-SKU listing, but mandatory for a multiple-SKU listing.\n\n**Note**: Price(s), Global Trade Item Numbers (GTINs), and the eBay Product ID (ePID) defined in the ended listing will be carried over in the relisted listing unless the seller desires to make updates. The quantity should be checked and updated as needed though.\n\n**Maximum number of items for a multiple-SKU listing**: 250."
    listing_terms: Optional["RelistListingTermsInput"] = Field(
        alias="listingTerms", default=None
    )
    "This object is used to provide listing terms details for the listing, including listing format, listing duration, payment terms, return policy, fulfillment terms, and more.\n\n**Note**: A majority of the listing terms defined in the ended listing will be carried over in the relisted listing unless the seller desires to make updates."
    listing_variations: Optional["RelistListingVariationsInput"] = Field(
        alias="listingVariations", default=None
    )
    "This object provides details on the available product variations within a multiple-SKU listing, and which traits are different for each of these variations. Products in a multiple-SKU listing tend to vary by one or more traits such as color and size, and interested buyers need to select which variation they want to purchase. For example, the `Blue, Large` t-shirt.\n\n**Note**: A majority of the variation information defined in the ended listing will be carried over in the relisted multiple-SKU listing unless the seller desires to make updates."
    marketplace: ListingMarketplace
    "This field is used to identify the eBay marketplace where the listing will be created. Generally, an ended listing will be relisted on the same eBay marketplace. See **ListingMarketplace** for list of supported enumeration values. It determines the regional settings, currency, and other marketplace-specific configurations."
    options: Optional["ListingOptionsInput"] = None
    "This object allows a user to run a **relistListing** mutation in validation mode, which means that the listing object will be validated, but a successful mutation will not relist a listing."
    product: Optional["RelistListingProductInput"] = None
    "This object is used to add or modify product data for the listing. Product data under this object includes title, description, product aspects, item condition, images, and more.\n\n**Note**: A majority of the product data defined in the ended listing will be carried over in the relisted listing unless the seller desires to make updates."


class RelistListingItemAvailabilityInput(BaseModel):
    """This type is used to update the available quantity for a purchasable item."""

    quantity_available: int = Field(alias="quantityAvailable")
    "The quantity available for an item. For auction listings, this value must always be 1, and it should still be 1 if the item in the ended auction listing didn't sell. For a multiple-SKU listing, each item variation can have its own quantity value, allowing sellers to manage inventory for each variation independently.\n\n**Note**: For a multiple-SKU listing, the quantity for an item variation can be se set to 0 if the SKU is temporarily out of stock, but a seller wishes to retain the variation and restock inventory at a later time.\n\n**Note**: It depends on how a listing was ended, but it is possible that any given purchasable item may still have quantity defined, but it is highly recommended that a seller revisits their inventory and makes sure that the quantity value is accurate."


class RelistListingItemCompatibilitiesInput(BaseModel):
    """This type is used to add or modify the list of motor vehicles or assemblies that are compatible with a Parts & Accessories item. This structured compatibility information helps buyers filter and find parts that are compatible with their specific vehicles."""

    item_compatibilities: Optional[list["RelistListingItemCompatibilityInput"]] = Field(
        alias="itemCompatibilities", default=None
    )
    "This array is used to add or update the list of compatible vehicles or assemblies through a set of name-value pairs such as *Year*, *Make*, and *Model*. The required/applicable names and values are specific to the primary category for the listing, and can be found using the [getCompatibilityPropertyNames](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyNames) and [getCompatibilityPropertyValues](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyValues) methods of the **Metadata API**.\n\n**Note**: The specified compatibility list of the ended listing will be retained, but this array will be needed if the seller wants to make any changes.\n\n**Maximum number of allowed compatibilities on the listing**: 3000"
    replace_all: Optional[bool] = Field(alias="replaceAll", default=None)
    "This field indicates if the entire compatibility list is to be deleted. If `true`, all existing compatibilities will be removed from the listing's compatibility list. If `false` or omitted, the compatibilities specified in the `itemCompatibilities` will be added or updated in the listing's compatibility list.\n\n**Default value**: false"


class RelistListingItemCompatibilityInput(BaseModel):
    """This type is used to add or modify the list of motor vehicles or assemblies that are compatible with a Parts & Accessories item. This structured compatibility information helps buyers filter and find parts that are compatible with their specific vehicles."""

    compatibilities: list["NameValuesPairInput"]
    "This array is used to add or modify the list of compatible vehicles or assemblies that are compatible with a Parts and Accessory item. The required/applicable names and values are specific to the primary category for the listing, and can be found using the [getCompatibilityPropertyNames](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyNames) and [getCompatibilityPropertyValues](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyValues) methods of the **Metadata API**.\n\n**Note**: If any changes are being made to the compatibility list, the full set of compatibility name-value pairs that you wish to be on the listing must be included, and not just the compatibilities that are being added or modified.\n\n**Maximum number of allowed compatibilities on the listing**: 3000\n**Maximum compatibility name length**: 65\n**Maximum compatibility value length**: 65"
    compatibility_notes: Optional[str] = Field(alias="compatibilityNotes", default=None)
    "The seller can use this field to add or modify compatibility notes pertaining to the parts compatibility being specified. For example, if this compatibility information applies to a vehicle, a seller may use this field to specify the placement of the part on a vehicle or the type of vehicle a part fits.\n\n**Note**: If this field is used, the text provided in the field will completely overwrite the current compatibility notes text if it exists for the listing.\n\n**Maximum length**: 500 characters"
    remove_compatibility_from_listing: Optional[bool] = Field(
        alias="removeCompatibilityFromListing", default=None
    )
    "This field indicates if the compatibility is to be deleted. If `true`, the compatibility specified by the `compatibilities` will be removed from the listing's compatibility list. If `false` or omitted, the compatibility specified by the `compatibilities` will be added or updated in the listing's compatibility list.\n\n**Default**: false"


class RelistListingItemConditionDescriptorInput(BaseModel):
    """This type is used to add or modify condition descriptor data (through name-value pairs) for a single graded and ungraded trading card listing in one of the following categories: *Non-Sport Trading Card Singles (183050)*, *CCG Individual Cards (183454)*, and *Sports Trading Card Singles (261328)*. Graded cards require the **Grader** and the **Grade** descriptors, while ungraded cards require a **Card Condition** descriptor unique to trading cards, such as 'Near mint or better'."""

    additional_information: Optional[str] = Field(
        alias="additionalInformation", default=None
    )
    "This field can be used to add or modify additional information about a condition descriptor. One example is using this field to specify the **Certification Number** for a graded card.\n\n**Note**: If this field is used, the text provided in the field will completely overwrite the current additional information text if it exists for the listing.\n\n**Maximum length**: 30 characters"
    name: Optional[str] = None
    "This field is used to add or change the alphanumeric identifier of the condition descriptor that maps to the condition descriptor name. The IDs for condition descriptor names can be found by using the [getItemConditionPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getItemConditionPolicies) method of the **Metadata API**, passing in the category ID as a filter query parameter. Condition descriptor names for graded cards include **Grader** and **Grade** (both required) and **Certification Number** (optional), and condition descriptor names for ungraded cards include **Card Condition**."
    values: Optional[list[str]] = None
    "This array is used to add or change the alphanumeric identifier of the condition descriptor value that maps to an actual value supported by the condition descriptor. For example, graded cards require **Grader** and **Grade** as condition descriptor names, so the value(s) in this array will show the organization that graded the card and the card's actual grade, which ranges from 1 to 10. The numeric IDs for condition descriptor values can be found by using the [getItemConditionPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getItemConditionPolicies) method of the **Metadata API**, passing in the category ID as a filter query parameter. Locate the Condition descriptor name first in the response, and then look for the corresponding values in the **conditionDescriptorValues** array of that response."


class RelistListingItemConditionInput(BaseModel):
    """This type is used to change the condition of the item, to add or modify the condition description for a used item, or to make any changes to the condition descriptor data for a single trading cards listing."""

    condition_description: Optional[str] = Field(
        alias="conditionDescription", default=None
    )
    "This field is used to add or modify additional details about a non-new item's physical state, including any defects, wear, or other characteristics that affect its condition. This field can be used for all categories except those that require the **conditionDescriptors** array.\n\n**Note**: If this field is used, the text provided in the field will completely overwrite the current condition description if one exists for the listing.\n\n**Maximum length**: 1000 characters"
    condition_descriptors: Optional[
        list["RelistListingItemConditionDescriptorInput"]
    ] = Field(alias="conditionDescriptors", default=None)
    "This array is used to add or modify item condition information (through name-value pairs) for a single graded and ungraded trading card listed in the following categories: *Non-Sport Trading Card Singles (183050)*, *CCG Individual Cards (183454)*, and *Sports Trading Card Singles (261328)*. Graded cards require the **Grader** and the **Grade** descriptors, while ungraded cards require a **Card Condition** descriptor unique to trading cards, such as 'Near mint or better'.\n\n**Note**: If any changes are being made to condition descriptor data, the full set of condition descriptor name-value pairs that you wish to be on the listing must be included, and not just the condition descriptor data that is being added or modified."
    condition_id: Optional[str] = Field(alias="conditionId", default=None)
    "This field is used to change the item's condition using the numeric identifier for a condition. Supported conditions and the text used to describe the conditions vary by marketplace and leaf category. Use the [getItemConditionPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getItemConditionPolicies) method to get the supported condition IDs and their descriptions for leaf categories.\n\n**Note**: The **conditionId** value will be retained from the original listing, so this field will generally not be needed unless the seller decides that a less appropriate item condition was being used previously."


class RelistListingItemInput(BaseModel):
    """This type is used to modify a specific purchasable item within a listing, allowing you to create, update, or remove them. It includes a unique combination of identifying characteristics such as global identifiers, listing terms, availability, price, and regulatory information requirements. Every listing contains at least one item, providing a unified approach that works transparently across simple single-SKU listings and complex multiple-SKU listing."""

    item_terms: Optional["RelistListingItemTermsInput"] = Field(
        alias="itemTerms", default=None
    )
    "This object is used to add or modify the pricing information, available quantity, and eco-participation fee (if applicable) for a purchasable item. Each item should have price and quantity."
    product: Optional["RelistListingItemProductInput"] = None
    "For either a single-SKU or a multiple-SKU listing, this object can be used to provide a Global Trade Item Number (GTIN) for a product or an eBay product ID (ePID). If the ePID is found or if a provided GTIN value is matched to an eBay catalog product, the product details of that product definition will prefill the relisted listing. For a multiple-SKU listing, the **traits** array is required and identifies the unique traits of the variation within that multiple-SKU listing. Common unique traits within a multiple-SKU listing are `Color` and `Size`. For example, a `Blue, Large` shirt. Each item in a multiple-SKU listing must have a unique combination of trait values."
    remove_item_from_listing: Optional[bool] = Field(
        alias="removeItemFromListing", default=None
    )
    "The field indicates whether to delete this variation. If set to true, the variation is removed from the listing. Note that this is only applicable for multiple-SKU listings; for single-SKU listings, the field value is ignored if included.\n\n**Default value**: false"
    sku: Optional[str] = None
    "The seller-defined Stock-Keeping Unit (SKU) that uniquely identifies a purchasable item in the listing. When updating a SKU-managed listing, the behavior of this field is conditional. For single-SKU listings, this field is ignored, as the listing is already identified by its SKU. For multiple-SKU listings, you must provide a variation's existing SKU to identify it for modification (e.g. changing its price). To add a new variation, you must assign it a new SKU, and this value must be unique for each variation in the listing.\n\n**Note**: For relist operations, the presence of a SKU in the item object will cause the listing to be treated as a multiple-SKU (MSKU) listing.\n\n**Maximum length**: 50 characters"


class RelistListingItemLocationInput(BaseModel):
    """This type is used to provide the item's physical location. Item location is required for every listing. The **country** field is always required, and either the **postalCode** or **location** must also be provided, but not necessarily both."""

    country: Optional[CountryAlpha2Code] = None
    "The two-letter country code, as defined in the ISO-3166 standard, must be specified in this field to indicate the country where the item is located. Please keep in mind that the item is often located in the same country as the listing marketplace, but this is not a requirement."
    location: Optional[str] = None
    "The field indicates the geographic location (city and state/province) where the listing is physically located. If you do not provide a value in this field, you must provide a value in the **postalCode** field and the field value will be derived from the postal code.\n\nFor the `CLASSIFIED_AD` format for Motor vehicles, the value provided in the field is used as item location only if the **addressLine1** and **addressLine2** fields of the **UpdateListingSellerContactInput** are not provided. If the **addressLine1** and **addressLine2** fields of the **UpdateListingSellerContactInput** are provided, the item location field value is ignored.\n\n**Maximum length**: 200 characters"
    postal_code: Optional[str] = Field(alias="postalCode", default=None)
    "The postal code (zip code) where the listing is physically located. Either the **location** field or the **postalCode** field must be specified or an error will occur. Postal/zip code format varies by region. e.g. US: 5-digit numeric codes (e.g., 12345), Australia: 4-digit numeric codes (e.g., 2000), GB: Variable-length alphanumeric codes with letters and numbers (e.g., SW1A 1AA). Other regions follow local postal service standards.\n\n**Maximum length**: 32 characters"


class RelistListingItemPricingTermsInput(BaseModel):
    """This type is used to add or modify price data for an item in a listing, including the price for a fixed price listing or the 'Buy it Now' price for an auction listing. Other price fields include auction starting bid price, auction reserve price, and other settings related to discount pricing features."""

    auction_price: Optional["RelistListingAuctionPriceInput"] = Field(
        alias="auctionPrice", default=None
    )
    "This object is used to add or modify auction-specific price settings including starting bid price and reserve price."
    fixed_price: Optional[str] = Field(alias="fixedPrice", default=None)
    "This field sets or modifies the price of a fixed price item or the 'Buy it Now' price for an auction listing. This field is mandatory for fixed price listings. The 'Buy it Now' option is disabled for an auction listing as soon as that listing has a qualifying bid. The price will be in the default currency for the marketplace for this listing. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format.\n\n**Note**: The **fixedPrice** values for all items in an ended fixed price listing should retain those values. The 'Buy it Now' price for an auction item may also be retained if the auction listing ended without bids. Regardless if the price values from the last listing have been retained or not, it is a good idea for the seller to evaluate the price(s) and make any necessary updates.\n\n**Note**: For relist operations when listing format is not provided, the mapping behavior depends on the presence of auction price object. If only `fixedPrice` is provided (no `auctionPrice` object), it will be treated as a fixed price listing. If `fixedPrice` is provided along with `auctionPrice` object, it will be treated as an auction listing."
    marketing_price: Optional["RelistListingMarketingPriceInput"] = Field(
        alias="marketingPrice", default=None
    )
    "This object is used to add or modify pricing and other settings related to the Minimum Advertised Price, Strikethrough Pricing, or eBay Outlet features. All three of these features are restricted and sellers must qualify to use them."


class RelistListingItemProductInput(BaseModel):
    """This type can be used to provide a Global Trade Item Number (GTIN) for a product or an eBay product ID (ePID). If the ePID is found or if a provided GTIN value is matched to an eBay catalog product, the product details of that product definition will prefill the relisted listing."""

    product_identifiers: Optional["RelistListingProductIdentifiersInput"] = Field(
        alias="productIdentifiers", default=None
    )
    "This object is used to provide a Global Trade Item Number (GTIN) or an eBay product ID (ePID) for a product. If an eBay catalog product is found that maps to a GTIN or an ePID, product details of that eBay catalog product will be used to populate the listing. The product details in a catalog product include product title, product description, aspects, eBay leaf category, and stock photo.\n\n**Note**: If an eBay catalog product is found and used to prefill a relisted listing, any other product-related details defined in the ended listed and/or provided by the seller may be dropped."
    traits: Optional[list["NameValuePairInput"]] = None
    "This array is mandatory for multiple-SKU listings and is used to provide the traits that make each item unique in context of the multiple-SKU listing. Each item in a multiple-SKU listing must have a unique combination of trait values, and the trait names and trait values specified here must be defined as available trait names and trait values in the **variationDetails** object. An error will be thrown if the specified traits do not match the variation traits defined in the **variationDetails** object.\n\n**Note**: The trait names and values must match the marketplace's language and locale.\n\n**Max allowed traits**: 5\n**Maximum length for trait names and values**: 65 characters"


class RelistListingItemsInput(BaseModel):
    """This type is used to modify an array of one or more purchasable items. A single-SKU listing will only have one item object, while a multiple-SKU listing will have numerous item objects. Each item object will have price, quantity, and global product identifiers if applicable. Item objects within multiple-SKU listings will show unique traits that differentiate them from the rest of the variations within the listing."""

    items: list["RelistListingItemInput"]
    'This array is used to manage the list of items or variations in the listing, allowing you to create, update, or remove them. For a single-SKU listing, this array must contain exactly one item. For a multiple-SKU listing, it must contain one item for each product variation (e.g., one for "Red / Large", one for "Blue / Small").\n\n**Maximum number of items for a multiple-SKU listing**: 250'


class RelistListingItemTermsInput(BaseModel):
    """This type is used to provide quantity and pricing information for a purchasable item. All SKUs within a multiple-SKU listing must have their own quantity and price values. All SKUs may have the same price, but prices also may vary by SKU. This object is also used to provided an eco-participation fee if applicable for the item."""

    availability: Optional["RelistListingItemAvailabilityInput"] = None
    "This object is used to provide the available quantity for a purchasable item. Quantity is mandatory for all purchasable items.\n\n**Note**: It depends on how a listing was ended, but it is possible that any given purchasable item may still have quantity defined, but it is highly recommended that a seller revisits their inventory and makes sure that the quantity value is accurate."
    extended_producer_responsibility: Optional[
        "RelistListingExtendedProducerResponsibilityInput"
    ] = Field(alias="extendedProducerResponsibility", default=None)
    "This object is used to add or modify an eco-participation fee for an item. An eco-participation fee is a mandatory charge designed to fund the recycling and proper disposal of certain products at the end of their lifecycle. Eco-participation fees are one part of the Extended Producer Responsibility regulation enforced in EU countries."
    pricing_terms: Optional["RelistListingItemPricingTermsInput"] = Field(
        alias="pricingTerms", default=None
    )
    "This object is used to provide price data for the item, including the price for a fixed price item or the *Buy it Now* price for an auction item. Other price fields include auction starting bid price, auction reserve price, and other settings related to discount pricing features.\n\n**Note**: Each item within a multiple-SKU listing can have its own price, allowing for different pricing based on traits (e.g., larger sizes might cost more than smaller ones).\n\n**Note**: Price settings will generally carry over from the ended listing, but it is highly recommended that the price data is rechecked and that any necessary adjustments are made."


class RelistListingLifecycleTermsInput(BaseModel):
    """This type is used to change the duration of the listing, and can also be used to set the future date when a relisted listing will become active."""

    listing_duration_in_days: Optional[ListingDurationInDays] = Field(
        alias="listingDurationInDays", default=None
    )
    "This field is used to change the duration of the listing that is to be relisted. All fixed price listings must be set to `GTC`(Good 'til Cancelled), but the listing duration days of auction and ad listings may vary based on marketplace and category. The [getListingTypePolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getListingTypePolicies) method can be used to see supported durations for each leaf category."
    scheduled_to_start_at: Optional[str] = Field(
        alias="scheduledToStartAt", default=None
    )
    "This field is used if the user wishes to publish the relisted listing at a future date and not right after a successful mutation. The timestamp specified in this field must be a future date. For more information on eBay scheduled listings, see the [Listing durations and timings](https://www.ebay.com/help/selling/listings/creating-managing-listings/selecting-listing-duration?id=4652) help topic."


class RelistListingLocalDistanceInput(BaseModel):
    """This type is used to add or modify the radius for a local listing, making it available to buyers within that specified area. The seller's supplied **postalCode** or **location** field value will be used as the center point for this radius."""

    distance: int
    "The numeric value for the radius. The unit of measurement for this value is specified in the **distanceUnit** field. This value defines the radius of the area around the seller's location where the listing will be visible to local buyers. The user can call the [getMotorsListingPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getMotorsListingPolicies) method of the **Metadata API** to get supported distances. Look for the [localListingDistances](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getMotorsListingPolicies#response.motorsListingPolicies.localListingDistances) array in the response."
    distance_unit: Optional[DistanceUnit] = Field(alias="distanceUnit", default=None)
    "The unit of measurement used for the **distance**. Currently, the only supported value is `MILES`."


class RelistListingManufacturerInput(BaseModel):
    """This type is used to add a product manufacturer contact or to update any of the data currently associated with the product manufacturer that is already defined in the listing. As a part of General Product Safety Regulation (GPSR) requirements, sellers operating in, or shipping to EU-based countries or Northern Ireland are conditionally required to provide product manufacturer information in their eBay listings."""

    address: Optional["RelistListingBusinessEntityAddressInput"] = None
    "This object adds or modifies the street address for the product manufacturer."
    company_name: Optional[str] = Field(alias="companyName", default=None)
    "This field adds or modifies the name of the company that manufactured the product. This field is required if manufacturer information is supplied.\n\n**Maximum length**: 100 characters"
    contact: Optional["RelistListingBusinessEntityContactInput"] = None
    "This object is used to add or modify the phone number, email address, and/or the Contact/Support page URL for the product manufacturer. At least one of the three is required if manufacturer information is supplied."


class RelistListingMarketingPriceInput(BaseModel):
    """This type adds or modifies pricing and other settings related to the Minimum Advertised Price, Strikethrough Pricing, or eBay Outlet features. All three of these features are restricted and sellers must qualify to use them."""

    made_for_outlet_comparison_price: Optional[str] = Field(
        alias="madeForOutletComparisonPrice", default=None
    )
    "This field is used to add or modify the price that will be displayed as the **Made for Outlet** comparison price for a listing, and can only be used if the listing will be displayed on an eBay Outlet page. This is a restricted feature that sellers must qualify to use. The price format must be according to the marketplace's currency format. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."
    minimum_advertised_price: Optional[str] = Field(
        alias="minimumAdvertisedPrice", default=None
    )
    "This field is used to add or modify the Minimum Advertised Price (MAP) for a listing. MAP is an agreement between suppliers (or manufacturers (OEM)) and the retailers (sellers) stipulating the lowest price a listing is allowed to be advertised at. Sellers can offer prices below MAP by means of other discounts. This only applies to fixed price listings and auction listings with the 'Buy It Now' option. This is a restricted feature that sellers must qualify to use. The price format must be according to the marketplace's currency format. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."
    minimum_advertised_price_exposure: Optional[
        ListingMinimumAdvertisedPriceExposure
    ] = Field(alias="minimumAdvertisedPriceExposure", default=None)
    "This field is only applicable for the Minimum Advertised Price feature, and controls whether the discounted price is shown to buyers prior to checkout by the buyer clicking on a link on the View Item page, or the discounted price is shown just prior to checkout when the buyer has clicked the Buy button. See **ListingMinimumAdvertisedPriceExposure** for the list of supported enumeration values."
    original_retail_price: Optional[str] = Field(
        alias="originalRetailPrice", default=None
    )
    "This **originalRetailPrice** price must be provided if a qualified seller is using the Strikethrough Price feature. The **originalRetailPrice** price is the actual retail price set by the manufacturer (OEM). The price specified in this field should always be more than the price specified in the **fixedPrice** field. The price format must be according to the marketplace's currency format. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."
    sold_off_ebay: Optional[bool] = Field(alias="soldOffEbay", default=None)
    "This field is only applicable for the Strikethrough Price feature, and is used to indicate whether or not the same item was being sold on another e-commerce site at the manufacturer suggested (OEM) retail price. If the Strikethrough Price feature is being used, either this field or the **soldOnEbay** field must be included and set to `true`, and it is acceptable for them both to be included and set to `true`. Set this field to `true` if the item was being sold on another e-commerce site at the manufacturer suggested (OEM) retail price."
    sold_on_ebay: Optional[bool] = Field(alias="soldOnEbay", default=None)
    "This field is only applicable for the Strikethrough Price feature, and is used to indicate whether or not the same item was being sold on an eBay marketplace at the manufacturer suggested (OEM) retail price. If the Strikethrough Price feature is being used, either this field or the **soldOffEbay** field must be included and set to `true`, and it is acceptable for them both to be included and set to `true`. Set this field to `true` if the item was being sold on an eBay marketplace at the manufacturer suggested (OEM) retail price."


class RelistListingMotorVehicleDepositInput(BaseModel):
    """This type is used when the seller requires a deposit to secure the purchase of a motor vehicle. The settings under this object include the amount of the deposit, when the deposit is due, and when the full payment of the motor vehicle is due."""

    days_to_make_full_payment: Optional[ListingTimeDuration] = Field(
        alias="daysToMakeFullPayment", default=None
    )
    "This field is used to set or modify the due date (in days) for the buyer to pay off the full balance of the motor vehicle. The clock starts on the full payment due date as soon as the buyer commits to buying the vehicle by clicking the 'Buy It Now' button, by winning the auction, or by the seller accepting that buyer's Best Offer/counteroffer. The supported values here are `DAYS_3` `DAYS_7`, `DAYS_10`, and `DAYS_14`."
    deposit_amount: Optional[str] = Field(alias="depositAmount", default=None)
    "This field sets or modifies the deposit amount to secure the purchase of a motor vehicle. This field is required if the seller is requiring a deposit. This deposit must be made immediately by the buyer if **immediatePay** is set to `true`, or within 24, 48, or 72 hours (set with **hoursToDeposit** field) if **immediatePay** is set to `false`.\n\n**Max value**: 2000 USD (non-immediate pay), 500 USD (immediate pay)"
    deposit_required: Optional[bool] = Field(alias="depositRequired", default=None)
    "This boolean field is included and set to `true` if the seller requires a deposit to secure the purchase of a motor vehicle.\n\n**Note**: If a motor vehicle deposit is currently required for the motor vehicle listing, but the seller wants to disable, the field can be included and set to `false`."
    hours_to_deposit: Optional[int] = Field(alias="hoursToDeposit", default=None)
    "This field is used to set the deadline (in hours) for the motor vehicle deposit. The deposit amount is specified in the **depositAmount** field. The clock starts on the deposit deadline as soon as the buyer commits to buying the vehicle by clicking the 'Buy It Now' button, by winning the auction, or by the seller accepting that buyer's Best Offer/counteroffer. The three supported integer values here are 24, 48, and 72 (hours). If **immediatePay** is `true`, and the listing qualifies for immediate payment (e.g. the 'Buy It Now' button is used), this field will not be applicable, since the buyer will be required to pay any deposit amount immediately (and not within 24, 48, and 72 hours)."


class RelistListingMotorVehicleIdentifierInput(BaseModel):
    """This type is needed for motor vehicle listings to provide the Vehicle Identification Number (VIN) or the Vehicle Registration Mark (VRM) for the motor vehicle."""

    vin: Optional[str] = None
    "This field is used to add or change the Vehicle Identifier Number (VIN) of the motor vehicle that is to be sold. The VIN or the VRM IDs are needed for motor vehicle listings."
    vrm: Optional[str] = None
    "This field is used to add or change the Vehicle Registration Mark (VRM) of the motor vehicle that is to be sold. The VIN or the VRM IDs are needed for motor vehicle listings."


class RelistListingOverrideShippingOptionInput(BaseModel):
    """This type is used to override the shipping costs for one or more domestic or international shipping service options defined in the fulfillment business policy being used for the listing. The shipping costs provided will only affect the listing and will not update the fulfillment business policy."""

    additional_unit_shipping_cost: Optional[str] = Field(
        alias="additionalUnitShippingCost", default=None
    )
    "This field is used to override the additional unit shipping cost set in the fulfillment business policy for the shipping service option identified through the corresponding **rank** field. The dollar value supplied here will be used when calculating the total shipping cost when a buyer is purchasing multiple quantities of the same line item. Note that this value should never be higher than the base shipping cost.\n\n**Note**: If the additional shipping cost of the corresponding shipping service was already overriding the cost set up in the fulfillment business policy, the dollar value supplied here will replace that value."
    international_shipping_option: Optional[bool] = Field(
        alias="internationalShippingOption", default=False
    )
    "This field is used to specify if the shipping service option identified through the corresponding **rank** field is a shipping service. The value of this field should be set to `false` if the shipping service is a domestic shipping service, and `true` if it is an international shipping service.\n\n**Default value**: false"
    rank: int
    "The integer value specified here identifies the shipping service in the fulfillment business policy whose cost value(s) will be overridden. This should be a positive integer from 1 to 4 if overriding a shipping service option that ships within the marketplace or from 5 to 9 if overriding a shipping service option that ships outside of the marketplace. A rank value of `1` means it is the first shipping option displayed in the View Item page."
    shipping_cost: Optional[str] = Field(alias="shippingCost", default=None)
    "This field is used to override the shipping cost set in the fulfillment business policy for the shipping service option identified through the corresponding **rank** field. The dollar value supplied here will be used when calculating the total shipping cost for the line item.\n\n**Note**: If the shipping cost of the corresponding shipping service was already overriding the cost set up in the fulfillment business policy, the dollar value supplied here will replace that value."


class RelistListingPackageDimensionsInput(BaseModel):
    """This type is used to add or modify the dimensions of the shipping package according to the unit of measurement applicable to the marketplace. When specifying the dimensions of the shipping package, all three values (length, width, and height) are required. The precision of the dimension values is up to two decimal places."""

    height: Optional[float] = None
    "The height (or depth) of the shipping package according to the unit of measurement applicable to the marketplace. For English measurement system, the supported unit of measurement is inches. For Metric measurement system, the supported unit of measurement is centimeters. The precision of the dimension values is up to two decimal places.\n\n**Minimum value**: 0.1\n**Maximum value**: As allowed by the selected shipping service."
    length: Optional[float] = None
    "The length of the shipping package according to the unit of measurement applicable to the marketplace. For English measurement system, the supported unit of measurement is inches. For Metric measurement system, the supported unit of measurement is centimeters. The precision of the dimension values is up to two decimal places.\n\n**Minimum value**: 0.1\n**Maximum value**: As allowed by the selected shipping service."
    width: Optional[float] = None
    "The width of the shipping package according to the unit of measurement applicable to the marketplace. For English measurement system, the supported unit of measurement is inches. For Metric measurement system, the supported unit of measurement is centimeters. The precision of the dimension values is up to two decimal places.\n\n**Minimum value**: 0.1\n**Maximum value**: As allowed by the selected shipping service."


class RelistListingPackageWeightInput(BaseModel):
    """This type is used to add or modify the weight of the shipping package according to the unit of measurement applicable to the marketplace. The weight of the shipping package is required when the listing is using the calculated shipping cost type. For English measurement system, the supported unit of measurement is pounds for **majorUnit** and ounces for **minorUnit**. For Metric measurement system, the supported unit of measurement is kilograms for **majorUnit** and grams for **minorUnit**."""

    major_unit: Optional[int] = Field(alias="majorUnit", default=None)
    "The major weight value of the shipping package according to the unit of measurement applicable to the marketplace. The major weight value is the whole number part of the weight. For English measurement system, the supported unit of measurement for **majorUnit** is pounds. For Metric measurement system, the supported unit of measurement for **majorUnit** is kilograms.\n\n**Note**: If the package weighs less than one pound or one kilogram, *0* can be used as the value for this field."
    minor_unit: Optional[int] = Field(alias="minorUnit", default=None)
    "The minor weight value of the shipping package according to the unit of measurement applicable to the marketplace. The minor weight value is the decimal part of the weight. For English measurement system, the supported unit of measurement for **minorUnit** is ounces. For Metric measurement system, the supported unit of measurement for **minorUnit** is grams.\n\n**Minimum value**: 0\n**Maximum value**: 15 for English measurement system (ounces); 999 for Metric measurement system (grams)."


class RelistListingPaymentTermsInput(BaseModel):
    """This type is used to modify various payment terms and information for the listing, including offline payment methods and motor vehicle deposit information. This object also has a **businessPolicyId** field that is used to associate a payment business policy with the listing."""

    business_policy_id: Optional[str] = Field(alias="businessPolicyId", default=None)
    "This field is used to add or change a payment business policy to use for the listing. If this field is used, none of the other fields in this object should be used since all payment settings are configured in the business policy instead. The [getPaymentPolicies](https://developer.ebay.com/api-docs/sell/account/resources/payment_policy/methods/getPaymentPolicies) method can be used to retrieve all payment business policies defined for a seller on an eBay marketplace."
    immediate_pay: Optional[bool] = Field(alias="immediatePay", default=None)
    '**Deprecated**: Immediate payment is no longer a seller setting, and this field no longer controls payment routing. eBay now determines whether immediate payment is required for each transaction type. For example, standard fixed-price listings and Motors listings with a deposit route buyers directly to checkout, while valid Commit to Buy cases (such as Freight, or Motors listings without a deposit request) continue to route to Commit to Buy. Any value submitted in this field is ignored.\n\nIf this field is submitted, the call still succeeds, and a warning is returned in the **warnings** array with the warning code `LSTNG_IMMEDIATE_PAY_DEPRECATED` and the message "Immediate pay is deprecated. eBay automatically determines whether immediate payment is required, and any provided value is ignored." This field will be retired in a future release and applications should stop sending this field.\n\n**Note**: This field is not applicable if the seller is using business policies.'
    motor_vehicle_deposit: Optional["RelistListingMotorVehicleDepositInput"] = Field(
        alias="motorVehicleDeposit", default=None
    )
    "This object is used when the seller requires a deposit to secure the purchase of a motor vehicle. The settings under this object include the amount of the deposit, when the deposit is due, and when the full payment of the motor vehicle is due.\n\n**Note**: This object is not applicable if the seller is using business policies."
    payment_instructions: Optional[str] = Field(
        alias="paymentInstructions", default=None
    )
    "This field is used if the seller wants to add or modify instructions related to payment.\n\n**Note**: If this field is included, the text provided will overwrite existing payment instructions if defined in the listing.\n\n**Note**: This field is not applicable if the seller is using business policies.\n\n**Maximum length**: 500 characters"
    payment_methods: Optional[list[ListingPaymentMethod]] = Field(
        alias="paymentMethods", default=None
    )
    "This array is used to modify the list of offline payment methods for listings that support offline transactions. Use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see the payment methods supported for a leaf category.\n\n**Note**: The full list of payment methods must be included in the array, and not just the new ones that are being added.\n\n**Note**: This array is not applicable if the seller is using business policies."


class RelistListingProductCategoriesInput(BaseModel):
    """This type is used to add or modify the primary eBay category for the listing, and optionally, add or modify a secondary eBay category and/or eBay store categories."""

    primary_category_id: Optional[str] = Field(alias="primaryCategoryId", default=None)
    "This field is used if the seller wishes to change the eBay primary category of the listing. The [getCategoryTree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategoryTree) or [getCategorySubtree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategorySubtree) methods of the [Taxonomy API](https://developer.ebay.com/api-docs/sell/taxonomy/resources/methods) can be used to retrieve leaf category IDs. The **leafCategoryTreeNode** boolean field indicates which categories are leaf categories.\n\n**Note**: If the eBay primary category is being changed, it is recommended that the user check to see if the optional, recommended, and required aspects are different for that new category and to make adjustments as needed."
    secondary_category_id: Optional[str] = Field(
        alias="secondaryCategoryId", default=None
    )
    "This field is used if the seller wishes to add or change the eBay secondary category of the listing. The [getCategoryTree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategoryTree) or [getCategorySubtree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategorySubtree) methods of the [Taxonomy API](https://developer.ebay.com/api-docs/sell/taxonomy/resources/methods) can be used to retrieve leaf category IDs. The **leafCategoryTreeNode** boolean field indicates which categories are leaf categories.\n\n**Note**: The secondary category must be different from the primary category."
    store_primary_category_id: Optional[str] = Field(
        alias="storePrimaryCategoryId", default=None
    )
    "This field is used if the seller wishes to change the eBay store primary category of the listing. If this field was not specified during the original creation of the listing, the listing is placed in the default *Other* category of the seller's eBay store. The [getStoreCategories](https://developer.ebay.com/api-docs/sell/stores/resources/store/methods/getStoreCategories) method of the [Stores API Overview](https://developer.ebay.com/api-docs/sell/stores/overview.html) can be used to retrieve the unique store category IDs for the seller.\n\n**Note**: eBay Stores can have up to three levels of store categories. Listings must only be placed in a store's terminal categories."
    store_secondary_category_id: Optional[str] = Field(
        alias="storeSecondaryCategoryId", default=None
    )
    "This field is used if the seller wishes to add or change the eBay store secondary category of the listing. This field is optional, but if specified, it must be a valid eBay store category ID. The [getStoreCategories](https://developer.ebay.com/api-docs/sell/stores/resources/store/methods/getStoreCategories) method of the [Stores API Overview](https://developer.ebay.com/api-docs/sell/stores/overview.html) can be used to retrieve the unique store category IDs for the seller.\n\n**Note**: eBay Stores can have up to three levels of store categories. Listings must only be placed in a store's terminal categories."


class RelistListingProductIdentifiersInput(BaseModel):
    """This type is used to match to and leverage the product details of a product defined in eBay's product catalog. The user can directly provide the identifier of the eBay catalog product, or they can provide a GTIN value that can possibly be matched to an eBay catalog product. When an eBay catalog product is used, the product title, product description, item specifics, and stock photo defined for that product will be used in the relisted listing."""

    ebay_product_id: Optional[str] = Field(alias="ebayProductId", default=None)
    "The unique identifier of an eBay catalog product. If this field is provided, the title, description, item specifics, and stock photo defined for that eBay product will be used in the resultant listing, overriding the seller provided information and/or the information defined in the ended listing. The [search](https://developer.ebay.com/api-docs/commerce/catalog/resources/product_summary/methods/search) method of the **Catalog API** can be used to search for eBay catalog products and get their IDs."
    global_identifiers: Optional["RelistListingGlobalProductIdentifiersInput"] = Field(
        alias="globalIdentifiers", default=None
    )
    "This object is used to specify a UPC, EAN, or ISBN value for a product, and optionally, try to match the value to an eBay catalog product so that the product details of that catalog product can be prefilled in the resultant listing. Some leaf categories require a GTIN, and the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method can be used to see if a leaf category requires a UPC, EAN, or ISBN."
    include_ebay_product_details: Optional[bool] = Field(
        alias="includeEbayProductDetails", default=None
    )
    "This field controls whether or not an eBay catalog product is leveraged to prefill a listing with that catalog product's details, including product title, product description, item specifics, and stock photo. If you want to use an eBay catalog product to populate your listing, you can either set this field to `true` or omit it entirely, as `true` is the default value. If you provide a GTIN (Global Trade Item Number) or eBay Product ID but do not want to use the corresponding eBay catalog product to prefill your listing, you must set this field to false. If set to `false`, you will be required to provide your own listing title, description, category, and at least one image. This is only applicable to single-SKU listings.\n\n**Default value**: true"


class RelistListingProductInput(BaseModel):
    """This type is used to add or modify common product details for the listing, including title, description, listing category, condition, product aspects, images, and more."""

    aspects: Optional[list[Optional["NameValuesPairInput"]]] = None
    "This array is used to set or modify name-value pairs that define the product aspects. Most leaf categories require at least a few aspects, and the listing will fail if these are not provided. The [getItemAspectsForCategory](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getItemAspectsForCategory) method can be used to see which aspects are required, recommended, or optional for a leaf category. This method also returns typical values for an aspect name and will indicate if an aspect name supports multiple values or just one value. For a multiple-SKU listing, only the common aspects will be specified in this array, and the pivoting aspects (aka traits) will be specified at the item level.\n\n**Note**: The specified aspects of the ended listing will be retained, but this array will be needed if the seller wants to make any changes. Changes most likely will be necessary if the primary eBay category is being changed.\n\n**Note**: If any changes are being made to product aspects, the full set of aspect name-value pairs that you wish to be on the listing must be included, and not just the aspects that are being added or modified.\n\n**Maximum length**: 65 characters for each aspect name and value."
    categories: Optional["RelistListingProductCategoriesInput"] = None
    "This object is used to change the primary eBay category for the listing, and optionally, to add or modify a secondary eBay category and/or eBay store categories.\n\n**Note**: The specified categories of the ended listing will be retained, but this object can be used in case the seller wants to change or add new categories."
    description: Optional[str] = None
    "This field is used to modify the full description of the product or group of products. HTML markup and inline CSS can be used. However, a seller can not use any active content in their listing description. Active content includes animation or video via JavaScript, Flash, plug-ins, or form actions. All active content will be blocked/removed from a listing. Sellers are only allowed to provide links to product videos, freight shipping services, or other legally required information, and when providing these links in the listing description, the secure 'https' protocol must be used instead of 'http'. In addition, any valid links to sites outside of eBay should use the target=\"_blank\" attribute in the a href tag so a new browser window will be loaded when the link is clicked instead of buyers being redirected off of eBay.\n\n**Note**: The **description** of the ended listing will be retained, so this field will only need to be included if the seller wishes to modify the description.\n\n**Maximum length**: 500,000 characters (including all markup tags/CSS)"
    image_urls: Optional[list[str]] = Field(alias="imageUrls", default=None)
    "This array is used to update the list of image URLs that will become photos in the listing's photo gallery. Most eBay categories support up to 24 photos per listing at no extra charge. The URLs used in this array must use 'https'. Either all eBay Picture Services (EPS) or all self-hosted picture URLs may be used in this array, but not a combination of both.\n\n**Note**: The list of images of the ended listing will be retained, but this array will be needed if the seller wants to add or remove any images.\n\n**Note**: The full set of image URLs that you wish to be images in the listing must be included, and not just the images that are being added.\n\n**Max images allowed on a listing**: 24"
    item_condition: Optional["RelistListingItemConditionInput"] = Field(
        alias="itemCondition", default=None
    )
    "This object is used to change the condition of the item, to add or modify the condition description for a used item, or to make any changes to the condition descriptor data for a single trading cards listing.\n\n**Note**: All condition information of the ended listing will be retained, but this object will be needed if the seller wants to make any changes."
    listing_compatibilities: Optional["RelistListingItemCompatibilitiesInput"] = Field(
        alias="listingCompatibilities", default=None
    )
    "This object is used to add or update the list of motor vehicles or assemblies that are compatible with a Parts & Accessories item. This structured compatibility information helps buyers filter and find parts that are compatible with their specific vehicles. Year, Make, and Model are typical aspects used to identify a motor vehicle.\n\n**Note**: The specified compatibility list of the ended listing will be retained, but this object will be needed if the seller wants to make any changes.\n\n**Max compatibilities allowed on a listing**: 3000"
    motor_vehicle_identifier: Optional["RelistListingMotorVehicleIdentifierInput"] = (
        Field(alias="motorVehicleIdentifier", default=None)
    )
    "This object is needed for motor vehicle listings and is used to add or change the Vehicle Identification Number (VIN) or the Vehicle Registration Mark (VRM) for the motor vehicle."
    title: Optional[str] = None
    "This field is used to modify the product title displayed on the listing. The **title** of the ended listing will be retained, so this field will only need to be included if the seller wishes to modify the title.\n\n**Maximum length**: 80 characters"
    video_ids: Optional[list[str]] = Field(alias="videoIds", default=None)
    "This array is used to add, replace, or remove a seller's video to the listing. A unique identifier for a seller's video is passed into this array to add a product video to the listing. Although a video can be added to a listing before it is in the `LIVE` state, the video won't be available for viewing in the listing until it does reach this state. To know more about the video upload process and various states for a video, see the [Media API documentation](https://developer.ebay.com/api-docs/sell/media/overview).\n\n**Note**: Currently, only one video may be added to each listing.\n\n**Note**: If set, the video attached to the ended listing will be retained, but this array will be needed if the seller wants to change or remove the video. If a video is already associated with a listing, but a new video ID is passed into this field, that video will replace the current one. To remove the current video and not add a new one, include this array as empty and the current video will be removed."


class RelistListingProductSafetyInput(BaseModel):
    """This type is used to add or modify product safety information for an item, including product safety statements and pictograms. The [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method can be used to see which leaf categories require or recommend product safety information."""

    additional_information: Optional[str] = Field(
        alias="additionalInformation", default=None
    )
    "This free-form text field is used to add or modify additional product safety information that goes beyond what is expressed through the pictogram(s) and/or safety statements.\n\n**Note**: This field cannot be used without the **pictogramCodes** and/or **statementCodes** arrays.\n\n**Note**: If this field is included, the text in this field will overwrite the current additional info text if it exists for the listing.\n\n**Maximum length**: 120 characters"
    pictogram_codes: Optional[list[str]] = Field(alias="pictogramCodes", default=None)
    "This array is used to add or modify one to four product safety pictogram codes, and if successful, the pictogram(s) associated with these codes will be displayed on the View Item page. The [getProductSafetyLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getProductSafetyLabels) method can be used to get these codes, and this method will also return the URLs to the pictograms so that these pictograms can be previewed before adding them to a listing.\n\n**Note**: All pictogram codes that the seller wishes to associate with the listing should be included in this array, and not just the new ones that are being added.\n\n**Max number of pictogram codes allowed**: 4 pictograms"
    statement_codes: Optional[list[str]] = Field(alias="statementCodes", default=None)
    "This array is used to add or modify one to eight product safety statement codes, and if successful, the safety statements associated with these codes will be displayed on the View Item page. The [getProductSafetyLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getProductSafetyLabels) method can be used to get these codes and the safety statements associated with them.\n\n**Note**: All statement codes that the seller wishes to associate with the listing should be included in this array, and not just the new ones that are being added.\n\n**Max number of statement codes allowed**: 8 statements"


class RelistListingRegionalProductCompliancePoliciesInput(BaseModel):
    """This type is used to attach one or more country-specific product compliance policies."""

    country_policies: list["RelistListingCountryPolicyInput"] = Field(
        alias="countryPolicies"
    )
    "This array is used to add or modify one or more country-specific product compliance policies.\n\n**Note**: All country-specific product compliance policies that the seller wants to be attached to the listing should be included in this array, and not just any new ones that are being added.\n\n**Max number of product compliance policies allowed per marketplace**: 6"


class RelistListingRegionalTakebackPoliciesInput(BaseModel):
    """This type is used to add or change country-specific takeback policies. Each country may only have one specific takeback policy."""

    country_policies: list["RelistListingCountryPolicyInput"] = Field(
        alias="countryPolicies"
    )
    "This array is used to specify a country-specific takeback policy. Each country may only have one country-specific takeback policy.\n\n**Note**: All country-specific takeback policies that the seller would like to apply to the listing must be included in this array, and not just the new policies being added.\n\n**Max number of takeback policies allowed per marketplace**: 1"


class RelistListingRegulatoryInput(BaseModel):
    """This type is used to add or modify various types of regulatory information for a listing, including energy efficiency labels, hazardous material information, product safety information, and more. Based on the listing category, sellers doing business in an EU country or Northern Ireland may be legally required to provide some of this regulatory information for listings."""

    document_ids: Optional[list[str]] = Field(alias="documentIds", default=None)
    "This array is used to attach one or more documents to the listing using their unique identifiers. The **Media API** is used to upload documents to a seller's account. See the [DocumentTypeEnum](https://developer.ebay.com/api-docs/commerce/media/types/api:DocumentTypeEnum) type of the **Media API** for the full list of supported document types.\n\n**Note**: The document ID values for all documents that the seller would like to attach to the updated listing must be included in this array, and not just the new ones that are being added.\n\n**Max number of document IDs allowed**: 10"
    energy_efficiency_label: Optional["RelistListingEnergyEfficiencyLabelInput"] = (
        Field(alias="energyEfficiencyLabel", default=None)
    )
    "This object is used to add or modify Energy Efficiency Label related information for such category types as appliances, smart phones, and tablets. Use the [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method to see which leaf categories require or recommend Energy Efficiency Label information."
    hazardous_material: Optional["RelistListingHazardousMaterialInput"] = Field(
        alias="hazardousMaterial", default=None
    )
    "This object is used to add or modify hazardous material related information about a product, including pictograms and statements. Use the [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method to see which leaf categories require or recommend hazardous material information."
    manufacturer: Optional["RelistListingManufacturerInput"] = None
    "This object is used to add a product manufacturer contact or to update any of the data currently associated with the product manufacturer that is already defined in the listing. As a part of General Product Safety Regulation (GPSR) requirements, sellers operating in, or shipping to EU-based countries or Northern Ireland are conditionally required to provide product manufacturer information in their eBay listings."
    product_safety: Optional["RelistListingProductSafetyInput"] = Field(
        alias="productSafety", default=None
    )
    "This object is used to add or modify product safety related information about a product, including pictograms and statements. Use the [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method to see which leaf categories require or recommend product safety information."
    repair_index_score: Optional[float] = Field(alias="repairIndexScore", default=None)
    "This field is used to add or modify the manufacturer's repair index score for a product. This value should be between 0.1 (extremely difficult to fix) to 10 (extremely easy to fix). A maximum of one digit to the right of the decimal point may be used. 0 or 0.0 should never be used as values as this would indicate that the product is not repairable.\n\n**Min value**: 0.1\n**Max value**: 10.0"
    responsible_persons: Optional[list["RelistListingResponsiblePersonInput"]] = Field(
        alias="responsiblePersons", default=None
    )
    "This array is used to add one or more responsible person contacts or to update any of the data currently associated with one or more of the responsible person entities that are already defined in the listing. As a part of General Product Safety Regulation (GPSR) requirements, sellers operating in, or shipping to EU-based countries or Northern Ireland are conditionally required to provide either the product manufacturer or responsible person(s) contact information in their eBay listings. This array is only necessary if the product manufacturer contact is not based in an EU country.\n\n**Note**: If the listing already has one or more responsible persons defined, all current data must be included in the array, even the data that is not changing.\n\n**Max number of EU responsible persons allowed**: 5"


class RelistListingResponsiblePersonInput(BaseModel):
    """This type is used to add one or more responsible person contacts or to update any of the data currently associated with one or more of the responsible person entities that are already defined in the listing. As a part of General Product Safety Regulation (GPSR) requirements, sellers operating in, or shipping to EU-based countries or Northern Ireland are conditionally required to provide either the product manufacturer or responsible person(s) contact information in their eBay listings."""

    address: Optional["RelistListingBusinessEntityAddressInput"] = None
    "This object is used to add or modify a street address for a responsible person."
    company_name: str = Field(alias="companyName")
    "This field is used to add or modify the company name associated with the responsible person.\n\n**Maximum length**: 100 characters"
    contact: Optional["RelistListingBusinessEntityContactInput"] = None
    "This object is used to add or modify the phone number, email address, and/or the Contact/Support page URL for the responsible person. At least one of the three is required if a responsible person is supplied."
    person_types: list[str] = Field(alias="personTypes")
    "This array is required for each responsible person specified, and the only allowed value is `EU_RESPONSIBLE_PERSON`.\n\n**Max number of person types allowed**: 1"


class RelistListingReturnTermsInput(BaseModel):
    """This input type is used to add or modify a domestic return policy or an international return policy (if the seller ships internationally) that is to be used for the listing. This type also has a **businessPolicyId** field that is used to associate a return business policy with the listing, and that must be used instead of the other fields in this type if the seller's account is opted into business policies."""

    business_policy_id: Optional[str] = Field(alias="businessPolicyId", default=None)
    "This field is used to add or change a return business policy to use for the listing. If this field is used, none of the other fields in this object should be used since all return policy settings are configured in the business policy instead. The [getReturnPolicies](https://developer.ebay.com/api-docs/sell/account/resources/return_policy/methods/getReturnPolicies) method can be used to retrieve all return business policies defined for a seller on an eBay marketplace."
    domestic_return_terms: Optional["RelistListingReturnTermsOptionsInput"] = Field(
        alias="domesticReturnTerms", default=None
    )
    "This object is used to modify the seller's domestic return policy for a listing, which includes whether or not the seller accepts returns for the item and the duration of the return period.\n\n**Note**: If the listing only has a domestic return policy set up, but the item is shipped internationally, the settings in this object will also apply to international returns.\n\n**Note**: This object is not applicable if the seller is using business policies."
    international_return_terms: Optional["RelistListingReturnTermsOptionsInput"] = (
        Field(alias="internationalReturnTerms", default=None)
    )
    "This object is used to add or modify the seller's international return policy for a listing, which includes whether or not the seller accepts returns for the item and the duration of the return period.\n\n**Note**: This object is not applicable if the seller is using business policies."
    return_instructions: Optional[str] = Field(alias="returnInstructions", default=None)
    "This free-form text field is used to add or modify details about a seller's return policy. Currently, this field is only supported on the EBAY_DE, EBAY_AT, EBAY_FR, EBAY_IT, and EBAY_ES marketplaces.\n\n**Note**: If this field is included, the text provided will overwrite existing return instructions if defined in the listing.\n\n**Note**: This field is not applicable if the seller is using business policies.\n\n**Maximum length**: 8000 (for EBAY_DE, EBAY_AT); 5000 (for EBAY_FR, EBAY_IT, EBAY_ES)."


class RelistListingReturnTermsOptionsInput(BaseModel):
    """This type is used to add or modify the seller's domestic or international return policy for a listing, which includes whether or not the seller accepts returns for the item and the duration of the return period."""

    refund_method: Optional[ListingRefundMethod] = Field(
        alias="refundMethod", default=None
    )
    "This field specifies the refund method that will be used if the buyer returns the item. This field must be included if the seller accepts returns for the item. Currently, the only supported value for this field is `MONEY_BACK`.\n\n**Note**: Although `MONEY_BACK_OR_REPLACEMENT` is defined in the schema, replacement items are not currently supported in Returns flow, so `MONEY_BACK` is the only option."
    return_accepted: Optional[bool] = Field(alias="returnAccepted", default=None)
    "This field is used to indicate whether or not the seller accepts returns for the item. This field set to `true` if the seller accepts returns for the item or 'false' if the seller does not accept returns for the item."
    return_duration: Optional[ListingTimeDuration] = Field(
        alias="returnDuration", default=None
    )
    "This field specifies the amount of time the buyer has to return an item. The return duration begins when the item is marked 'delivered' at the buyer's specified ship-to location. This field must be included if the seller accepts returns for the item, and sets the number of days that a buyer has to return the item for a full refund. Supported values are `DAYS_14`, `DAYS_30`, and `DAYS_60`. The supported return periods can vary by category (with `DAYS_14` limited to just a few categories), and the [getReturnPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getReturnPolicies) method of the **Metadata API** can be used to see the supported return periods for a category."
    return_shipment_invoicee: Optional[str] = Field(
        alias="returnShipmentInvoicee", default=None
    )
    "This option specifies either the buyer or the seller as the party who pays for return shipping charges. This field must be included if the seller accepts returns for the item, and specifies the person responsible for return shipping costs if the item is returned due to a buyer remorse. See [`Invoicee`] for the list of supported enumeration values. The seller is always responsible for return shipping costs when an item is being returned due to a Significantly not as described (SNAD) issue."


class RelistListingSellerContactHoursInput(BaseModel):
    """This type is used to specify the days and times when a seller may be contacted regarding a classified ad listing. This object is used by the **primarySellerContactHours** and **secondarySellerContactHours** objects and the days specified here should not overlap between the two."""

    any_time: Optional[bool] = Field(alias="anyTime", default=None)
    "This field can be included and set to `true` if the seller is available the full 24 hours on the days specified through the **supportOnDays** field. If this field is set to `true`, the **supportHoursStartAt** and **supportHoursEndAt** fields should not be used."
    support_hours_end_at: Optional[str] = Field(alias="supportHoursEndAt", default=None)
    "This field is used to indicate the end time of support hours for the days specified through the **supportOnDays** field. Military time should be used here and times should be on the hour or half hour (e.g. 9:00, 9:30, etc.). The **supportHoursStartAt** and **supportHoursEndAt** fields are always used together and the **supportHoursEndAt** value should always be later than the **supportHoursStartAt** value.\n\n**Note**: If the **anyTime** is set to `true`, the **supportHoursStartAt** and **supportHoursEndAt** fields should not be used."
    support_hours_start_at: Optional[str] = Field(
        alias="supportHoursStartAt", default=None
    )
    "This field is used to indicate the start time of support hours for the days specified through the **supportOnDays** field. Military time should be used here and times should be on the hour or half hour (e.g. 9:00, 9:30, etc.). The **supportHoursStartAt** and **supportHoursEndAt** fields are always used together and the **supportHoursStartAt** value should always be earlier than the **supportHoursEndAt** value.\n\n**Note**: If the **anyTime** is set to `true`, the **supportHoursStartAt** and **supportHoursEndAt** fields should not be used."
    support_on_days: Optional[ListingDaysCode] = Field(
        alias="supportOnDays", default=None
    )
    "This field is used to specify the block of days that the support hours will apply to. See [`ListingDaysCode`] for the list of supported enumeration values."


class RelistListingSellerContactInput(BaseModel):
    """This type is used for classified ad listings, and provides contact information for the seller, including days and hours when the seller accepts inquiries from potential buyers."""

    address_line_1: Optional[str] = Field(alias="addressLine1", default=None)
    "The first line of the street address of the seller."
    address_line_2: Optional[str] = Field(alias="addressLine2", default=None)
    "The second line of the seller's street address. This field is not always used, but can be used for secondary address information such as `Suite Number` or `Apt Number`."
    contact_by_email_enabled: Optional[bool] = Field(
        alias="contactByEmailEnabled", default=None
    )
    "This field is used to indicate whether potential buyers can contact the seller via email. A value of `true` in this field indicates that potential buyers can contact the seller of the listing via email."
    country: Optional[CountryAlpha2Code] = None
    "The two-letter [ISO 3166 Country Codes](https://www.iso.org/iso-3166-country-codes.html) to indicate which country the seller is located."
    county: Optional[str] = None
    "The county where the seller resides."
    phone: Optional[str] = None
    "The seller's phone number."
    primary_seller_contact_hours: Optional["RelistListingSellerContactHoursInput"] = (
        Field(alias="primarySellerContactHours", default=None)
    )
    "This object is used to add or modify the seller's primary support days and hours. This will generally be used to show support hours on weekdays. This object should always be provided to let potential buyers know when the seller may be contacted."
    secondary_seller_contact_hours: Optional["RelistListingSellerContactHoursInput"] = (
        Field(alias="secondarySellerContactHours", default=None)
    )
    "This object is used to provide the seller's secondary support days and hours. This will generally be used to show support hours on weekends if the support hours vary on weekends."


class RelistListingShippingOptionsInput(BaseModel):
    """This type is used to modify information on domestic and international shipping, including the shipping cost type used (flat vs. calculated) and the shipping service options available to ship the item. There is also a field to add or change a shipping rate table to use against the listings and fields to add or change a shipping discount."""

    combined_shipping_rule_id: Optional[str] = Field(
        alias="combinedShippingRuleId", default=None
    )
    "This field is included to add, change or remove a specific flat or calculated shipping discount for the listing. The numeric identifier for the shipping discount is passed into this field. The [GetShippingDiscountProfiles](https://developer.ebay.com/devzone/xml/docs/Reference/eBay/GetShippingDiscountProfiles.html) call can be used to retrieve the numeric IDs of the shipping discounts defined for the seller's account. The shipping cost type must match the shipping discount type being enabled or the shipping discount will not be active in the listing.\n\n**Note**: To remove the existing combined shipping rule, include this field and leave value as empty."
    cost_type: Optional[ListingShippingType] = Field(alias="costType", default=None)
    "This field is used to change the shipping cost type for locations within marketplace and outside of marketplace shipping. Note that all of the specified shipping services should support the shipping cost type specified here.\n\n**Note**: To specify local pick only option for listings, set this field to `NOT_SPECIFIED`."
    package_handling_cost: Optional[str] = Field(
        alias="packageHandlingCost", default=None
    )
    "This field is included to add, modify, or remove a flat-rate handling cost for shipping. This cost is in addition to whatever the final shipping cost is based on the buyer's location and selected shipping service option.\n\n**Note**: To remove the existing package handling cost, include this field and set value to `0.0`."
    promotional_shipping: Optional[bool] = Field(
        alias="promotionalShipping", default=None
    )
    "This field is used to enable or disable a seller's promotional shipping discount for the listing. A seller can only have one promotional shipping discount active on a marketplace. The [GetShippingDiscountProfiles](https://developer.ebay.com/devzone/xml/docs/Reference/eBay/GetShippingDiscountProfiles.html) call can be used to retrieve the details of the promotional shipping discount, and the [SetShippingDiscountProfiles](https://developer.ebay.com/devzone/xml/docs/Reference/eBay/SetShippingDiscountProfiles.html) call can be used to add/modify the promotional shipping discount."
    shipping_rate_table_id: Optional[str] = Field(
        alias="shippingRateTableId", default=None
    )
    "This field is included to add, change or remove a location within marketplace and outside of marketplace rate table for the listing. Shipping rate tables let sellers customize flat-rate shipping costs based on buyer's location and selected shipping service level. The numeric identifier for the shipping rate table is passed into this field. The numeric IDs for a seller's shipping rate tables can be retrieved with the [getRateTables](https://developer.ebay.com/api-docs/sell/account/resources/rate_table/methods/getRateTables) method, and details on a specific shipping rate table can be retrieved with the [getRateTable](https://developer.ebay.com/api-docs/sell/account/v2/resources/rate_table/methods/getRateTable) method. The [updateShippingCost](https://developer.ebay.com/api-docs/sell/account/v2/resources/rate_table/methods/updateShippingCost) method can be used to modify the shipping costs for a shipping rate table.\n\n**Note**: The shipping cost type must be set to flat-rate to use a shipping rate table.\n\n**Note**: To remove the existing shipping rate table, include this field and leave value as empty."


class RelistListingShippingPackageSpecificationsInput(BaseModel):
    """This type is used to add or modify information about the shipping package that will be used to ship the item, and includes package type, weight, and dimensions."""

    irregular_package: Optional[bool] = Field(alias="irregularPackage", default=None)
    "This field should be included if the seller wants to mark the shipping package as irregular size or if the seller wishes to undo this setting. A shipping carrier may charge additional handling fees for an irregular package."
    measurement_system: Optional[MeasurementSystem] = Field(
        alias="measurementSystem", default=None
    )
    "The measurement system used by the marketplace for the package dimensions and weight. If the value is not supplied, the default measurement system for the marketplace will be used. See [`MeasurementSystem`] for the list of supported enumeration values."
    package_dimensions: Optional["RelistListingPackageDimensionsInput"] = Field(
        alias="packageDimensions", default=None
    )
    "This object is used to add or modify the dimensions of the shipping package."
    package_type: Optional[ListingPackageType] = Field(
        alias="packageType", default=None
    )
    "This field is used to change the type of package used to ship the item. See [`ListingPackageType`] for the list of supported enumeration values."
    package_weight: Optional["RelistListingPackageWeightInput"] = Field(
        alias="packageWeight", default=None
    )
    "This object is used to add or modify the weight of the shipping package. The weight of the shipping package is required when the listing is using the calculated shipping cost type."


class RelistListingShippingServiceInput(BaseModel):
    """This type is used to modify the list of domestic or international shipping service options that are available to the buyer for shipment of the item, and the costs associated with using each one. Each available shipping service option is identified through the **shippingServiceCode** field."""

    additional_unit_shipping_cost: Optional[str] = Field(
        alias="additionalUnitShippingCost", default=None
    )
    "This field adds or modifies the flat-rate shipping cost to ship each additional unit of the item using the corresponding shipping service. This field is required for multiple-quantity, fixed price listings using flat-rate shipping. The cost specified in this field must be the same or lower than the cost specified in the **shippingCost** field, with the idea being that multiple quantities of the line item might be shipped in the same shipping package, decreasing the per-unit cost for shipping."
    included_ship_to_locations: Optional[list["ListingShippingLocationInput"]] = Field(
        alias="includedShipToLocations", default=None
    )
    "This array is used to add or modify the list of geographical regions or individual countries that the corresponding international shipping service operates in.\n\n**Note**: The full list of shipping locations must be included if any changes are being made, and not just the ones that are being added."
    rank: Optional[int] = None
    "The integer value specified here controls the order in which the corresponding shipping service will be displayed in the View Item page. This should be a positive integer from 1 to 4 for a shipping service that ships within the marketplace or from 5 to 9 for a shipping service that ships outside of the marketplace. A rank value of `1` means it is the first shipping option displayed in the View Item page. If this field is not used, the rank and hence order of the shipping services will depend on the order they are specified under the **shippingServices** array."
    shipping_cost: Optional[str] = Field(alias="shippingCost", default=None)
    "This field adds or modifies the flat-rate shipping cost to ship one unit of the item using the corresponding shipping service. This field is required for each shipping service if flat-rate shipping is being used. This field must still be included and set to `0.0` if the corresponding shipping service is offered free of charge to the buyer."
    shipping_service_code: Optional[str] = Field(
        alias="shippingServiceCode", default=None
    )
    "This field identifies the domestic or international shipping service and is required for each specified shipping service. Use the [getShippingServices](https://developer.ebay.com/api-docs/sell/metadata/resources/shipping:marketplace/methods/getShippingServices) method to retrieve the full list of domestic and international shipping services supported on a marketplace. The enumeration values representing each shipping service option are returned in the [shippingService](https://developer.ebay.com/api-docs/sell/metadata/resources/shipping:marketplace/methods/getShippingServices#response.shippingServices.shippingService) fields of the **getShippingServices** response."


class RelistListingShippingTermsInput(BaseModel):
    """This type is used to modify information about where the item can be shipped, the shipping cost type, the shipping service options offered, the handling time, applicable shipping discounts, and more."""

    business_policy: Optional["RelistShippingBusinessPolicyInput"] = Field(
        alias="businessPolicy", default=None
    )
    "This field is used to provide information about the shipping business policy to be used for the listing. If this field is used, none of the other fields in RelistListingShippingTermsInput object should be used since all shipping settings are configured in the business policy instead. The [getFulfillmentPolicies](https://developer.ebay.com/api-docs/sell/account/resources/fulfillment_policy/methods/getFulfillmentPolicies) method can be used to retrieve all fulfillment business policies defined for a seller on an eBay marketplace."
    buyer_responsible_for_shipping: Optional[bool] = Field(
        alias="buyerResponsibleForShipping", default=None
    )
    "This field is only applicable to motor vehicle listings and indicates if the buyer is responsible for shipping or picking up the purchased vehicle.\n\n**Note**: This field is not applicable if business policies are being used by the seller."
    excluded_ship_to_locations: Optional[list["ListingShippingLocationInput"]] = Field(
        alias="excludedShipToLocations", default=None
    )
    "This array is used to add or modify locations where the seller will not ship the item. The values specified in this array can be continents, geographical regions, countries, or special locations within the marketplace. The **excludedShipToLocations** and **includedShipToLocations** lists should not contradict one another. If there is a contradiction between the shipping exclusions and inclusions, the exclusion usually takes precedence. This means if a location is both included and excluded, it will be treated as excluded.\n\n**Note**: The entire array of excluded shipping locations must be included if the list is being updated, and not just locations that are being added.\n\n**Note**: This array is not applicable if business policies are being used by the seller."
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration", default=None
    )
    "This field indicates how many business days that the seller needs to ship the item after payment is made by the buyer. The handling time is required by most categories. Top-rated sellers typically set the handling time to 0 or 1 day, but longer handling times are supported.\n\n**Note**: This field is not applicable if business policies are being used by the seller."
    included_ship_to_locations: Optional[list["ListingShippingLocationInput"]] = Field(
        alias="includedShipToLocations", default=None
    )
    "This array is used to add or modify locations where the seller will ship the item. The values specified in this array can be continents, geographical regions or countries. The **excludedShipToLocations** and **includedShipToLocations** lists should not contradict one another. If there is a contradiction between the shipping exclusions and inclusions, the exclusion usually takes precedence. This means if a location is both included and excluded, it will be treated as excluded.\n\n**Note**: The entire array of shipping locations must be included if the list is being updated, and not just locations that are being added.\n\n**Note**: This array is not applicable if business policies are being used by the seller."
    marketplace_shipping_options: Optional["RelistListingShippingOptionsInput"] = Field(
        alias="marketplaceShippingOptions", default=None
    )
    "This object is used to modify information on shipping options local to the country of themarketplace, including the shipping cost type used (flat vs. calculated). There is also a field to add or change a shipping rate table to use against the listings and fields to add or change a shipping discount.\n\n**Note**: This object is not applicable if business policies are being used by the seller."
    non_marketplace_shipping_options: Optional["RelistListingShippingOptionsInput"] = (
        Field(alias="nonMarketplaceShippingOptions", default=None)
    )
    "This object is used to modify information on shipping options not local to the country of the marketplace, including the shipping cost type used (flat vs. calculated). There is also a field to specify a shipping rate table to use against the listings and fields to add or change a shipping discount.\n\n**Note**: This object is not applicable if business policies are being used by the seller."
    shipping_services: Optional[list["RelistListingShippingServiceInput"]] = Field(
        alias="shippingServices", default=None
    )
    "This array is used to provide information on one or more shipping services that are available to the buyer for shipment of the item, and the costs associated with using each one. Each available shipping service option is identified through the **shippingServiceCode** field.\n\n**Note**: Up to 10 shipping service options may be specified per listing, with up to five 'marketplace' shipping options and up to five 'non-marketplace' shipping options.\n\n**Note**: This array is not needed if business policies are being used by the seller."


class RelistListingTaxTermsInput(BaseModel):
    """This type is used to add or modify various tax information, including VAT rates, sales tax rates tor US territories and Canadian provinces, and special tax category codes."""

    sales_tax_applicable_to_shipping: Optional[bool] = Field(
        alias="salesTaxApplicableToShipping", default=None
    )
    "This field is included and set to `true` if the seller wants the sales tax rate for the jurisdiction to apply to the cumulative amount of item cost and shipping charges, or set to `false` if the seller does not want sales tax to apply to shipping charges. This field is only applicable if the **salesTaxPercentage** and **salesTaxJurisdictionId** fields are also set."
    sales_tax_jurisdiction_id: Optional[str] = Field(
        alias="salesTaxJurisdictionId", default=None
    )
    "This field is used to specify a US territory or a Canadian province that will be charged the sales tax rate specified in the **salesTaxPercentage** field. The supported US territories are `AS` (America Samoa), `GU` (Guam), `MP` (Northern Mariana Islands), `PW` (Palau), and `VI` (US Virgin Islands). The two-letter codes for Canadian provinces can be found here on the [Government of Canada](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/completing-slips-summaries/financial-slips-summaries/return-investment-income-t5/provincial-territorial-codes.html) website.\n\n**Note**: Sales tax rates are only applicable on the EBAY_US, EBAY_CA and EBAY_CAFR marketplaces."
    sales_tax_percentage: Optional[str] = Field(
        alias="salesTaxPercentage", default=None
    )
    "This field is used along with **salesTaxJurisdictionId** field to set or modify the sales tax rate for a specific US territory or a Canadian province. The percentage set here will be applied to sale price as the sales tax for the order line item. The value passed in is stored with a precision of 1 digits after the decimal point.\n\n**Note**: Sales tax rates are only applicable on the EBAY_US, EBAY_CA and EBAY_CAFR marketplaces."
    sales_tax_table_used: Optional[bool] = Field(
        alias="salesTaxTableUsed", default=None
    )
    "This field is included and set to `true` if the seller has an account level sales tax table set up and wishes to use the sales tax rates set up in that table. If this field is set to `true`, the values contained in the other sales tax fields (if set) in this object will be overridden by the values set in the sales tax table."
    third_party_tax_category_code: Optional[str] = Field(
        alias="thirdPartyTaxCategoryCode", default=None
    )
    "This field is used to provide a special category of tax such as a recycling fee or disposal tax."
    vat_percentage: Optional[str] = Field(alias="vatPercentage", default=None)
    "This field is used to set or modify the VAT (Value-added Tax) percentage rate that will be charged to buyers when an item is purchased from the listing. VAT is not applicable to all countries, including the US. Allowed VAT percentage rates can vary by region/country, so sellers should be aware of the rates they are legally required/allowed to charge, and they are responsible for charging the correct VAT rate. Only one digit is allowed to the right of the decimal point."
    vat_recognized_business_seller: Optional[bool] = Field(
        alias="vatRecognizedBusinessSeller", default=None
    )
    "This field should be included and set to `true` if the seller is registered on the listing site as a Business Seller and intends to use listing features that are offered to business users only. This field must be included and set to `true` if the **vatRestrictedToBusinessUser** field is also included and set to `true`."
    vat_restricted_to_business_user: Optional[bool] = Field(
        alias="vatRestrictedToBusinessUser", default=None
    )
    "This field is included and set to `true` if a business seller wishes to make the listing exclusively available to potential buyers registered on eBay as business users. This feature is only applicable to business sellers residing in Germany, Austria, or Switzerland who are listing in a B2B VAT-enabled category on the eBay Germany (EBAY_DE), Austria (EBAY_AT), or Switzerland (EBAY_CH) marketplaces. To set this field as `true`, the **vatRecognizedBusinessSeller** field must also be included and set to `true`."


class RelistListingTermsInput(BaseModel):
    """This type is used to add or modify listing terms details for the listing, including listing duration, item location, return policy, fulfillment terms, and more."""

    ads_seller_contact: Optional["RelistListingSellerContactInput"] = Field(
        alias="adsSellerContact", default=None
    )
    "This object is used for classified ad listings, and adds or modifies contact information for the seller, including days and hours when the seller accepts inquiries from potential buyers."
    best_offer_terms: Optional["RelistListingBestOfferTermsInput"] = Field(
        alias="bestOfferTerms", default=None
    )
    "This object is used if the seller wishes to make changes to **Best Offer** settings, including enabling or disabling the Best Offer feature, or to add, modify, or remove the auto-accept and auto-reject thresholds."
    buyer_restrictions: Optional["RelistListingBuyerRestrictionsInput"] = Field(
        alias="buyerRestrictions", default=None
    )
    "This object is used to disable or enable a seller's account-level buyer restrictions and/or set or modify a quantity limit per buyer threshold for a multiple-quantity, fixed price listing."
    charity: Optional["RelistListingCharityInput"] = None
    "This object is used if the seller wishes to make the listing a charitable listing, or if a charity is already set up, this object is used to change the charitable organization and/or the donation percentage per sale.\n\n**Note**: eBay for Charity is only supported on the eBay US, eBay UK, eBay Germany, and eBay Canada marketplaces."
    custom_policies: Optional["RelistListingCustomPoliciesInput"] = Field(
        alias="customPolicies", default=None
    )
    "This object is used to add or modify global or country-specific product compliance and/or takeback policies for a listing."
    fulfillment_terms: Optional["RelistListingFulfillmentTermsInput"] = Field(
        alias="fulfillmentTerms", default=None
    )
    "This object is used to modify details on how the item will be delivered to the buyer. The data under this object includes available shipping services, ship-to and excluded shipping locations, shipping costs, package details, and more. This object also has a **businessPolicyId** field that is used to associate a fulfillment business policy with the listing, and that must be used instead of the other fields in this object if the seller's account is opted into business policies."
    hide_participation: Optional[bool] = Field(alias="hideParticipation", default=None)
    "This field can be included and set to `true` if the seller wishes to make the listing private. With private listings, the eBay user and feedback scores for bidders and buyers are obfuscated to everyone except for the seller. If the ended listing was a private listing and the seller does not wish to keep this setting, this field should be included and set to `false`."
    international_site_visibility: Optional[list[CrossBorderTradingRegion]] = Field(
        alias="internationalSiteVisibility", default=None
    )
    "This array can be used if the seller wishes to add or modify site visibility settings. With site visibility, sellers can choose to actively display their listing on one or more other eBay marketplaces for a small fee. Currently, this feature can only be used on the EBAY_US, EBAY_CA, EBAY_GB, and EBAY_IE marketplaces. EBAY_US and EBAY_CA listings can specify `UNITED_KINGDOM` in this array to have their listing displayed on the EBAY_GB and EBAY_IE marketplaces, and EBAY_GB and EBAY_IE listings can specify `NORTH_AMERICA` in this array to have their listing display on the EBAY_US and EBAY_CA marketplaces."
    item_location: Optional["RelistListingItemLocationInput"] = Field(
        alias="itemLocation", default=None
    )
    "This object is used to change the actual physical location of the item(s) in this listing. The **country** field is always required, and then either the **location** or **postalCode** must be provided, but not necessarily both."
    lifecycle_terms: Optional["RelistListingLifecycleTermsInput"] = Field(
        alias="lifecycleTerms", default=None
    )
    "This object is used to change the duration of the listing, and can also be used to set a future date when the listing will become active."
    listing_format: Optional[ListingFormatType] = Field(
        alias="listingFormat", default=None
    )
    "This field can be used if the seller wishes to change the listing format. See [`ListingFormatType`] for the list of supported enumeration values.\n\n**Note**: If the listing format is being changed, there's a good chance that many other fields will need to be changed, added, or removed just because the requirements for each listing format are different."
    local_listing_distance: Optional["RelistListingLocalDistanceInput"] = Field(
        alias="localListingDistance", default=None
    )
    "This object is used to add or modify the radius for a Motors Local Listing. The value supplied in the **distance** field sets the radius of the area in which the vehicle will be available and exposed to interested local buyers. The seller's supplied **postalCode** or **location** field value will be used as the center point for this radius. You can use the [getMotorsListingPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getMotorsListingPolicies) method of the **Metadata API** to get the supported listing distance values for a leaf category. Seller provide the unit of measurement for the **distance** value through the **distanceUnit** field."
    lot_size: Optional[int] = Field(alias="lotSize", default=None)
    "This field is needed to modify the lot size for the lot-enabled listing. With lot-enabled listing, the seller is selling a set of two or more similar/related items as a part of one listing. An example of a lot listing might be a collection of children's clothes. The value specified in this field will be the number of distinct items in the lot. Not all leaf categories support lot listings, and the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method can be used to see which leaf categories do support lot listings.\n\n**Minimum value**: 2\n**Maximum value**: 450,000"
    mapping_reference_id: Optional[str] = Field(
        alias="mappingReferenceId", default=None
    )
    "A reference identifier used to attribute the source of data across API families. This ID is returned in the response of the **listingPreviewsCreationTaskById** query of the **Inventory Mapping API**. To ensure continuity and traceability of the data flow, it is strongly recommend that you include this reference ID in any create, update, or relist mutation. Using this ID associates any mutations with the listing preview referenced to create or update the listing.\n\n**Maximum length**: 25"
    payment_terms: Optional["RelistListingPaymentTermsInput"] = Field(
        alias="paymentTerms", default=None
    )
    "This object is used to modify payment terms and information for the listing, including offline payment methods and motor vehicle deposit information. This object also has a **businessPolicyId** field that is used to associate a payment business policy with the listing, and that must be used instead of the other fields in this object if the seller's account is opted into business policies. This object is optional for sellers not opted into business policies."
    regulatory: Optional["RelistListingRegulatoryInput"] = None
    "This object is used to add or modify various types of regulatory information for a listing, including energy efficiency labels, hazardous material information, product safety information, and more. Based on the listing category, sellers doing business in an EU country or Northern Ireland may be legally required to provide some of this regulatory information for listings."
    return_terms: Optional["RelistListingReturnTermsInput"] = Field(
        alias="returnTerms", default=None
    )
    "This object is used to modify a domestic return policy and/or an international return policy (if the seller ships internationally) that is to be used for the listing. This object also has a **businessPolicyId** field that is used to associate a return business policy with the listing, and that must be used instead of the other fields in this object if the seller's account is opted into business policies. With the exception of a few categories, this object is generally required even if the seller's *return policy* is to not accept returns."
    seller_custom_data: Optional[str] = Field(alias="sellerCustomData", default=None)
    "This field is used by the seller to add or modify custom, application-specific data associated with the listing. The string specified here is stored by eBay with the listing but it is not used by eBay in any way other than that.\n\n**Note**: If this field is included, the text provided will overwrite the custom data text that is currently associated with the listing.\n\n**Maximum length**: 32"
    tax_terms: Optional["RelistListingTaxTermsInput"] = Field(
        alias="taxTerms", default=None
    )
    "This object is used to add or modify various tax information, including VAT rates, sales tax rates to US territories and Canadian provinces, and special tax category codes."
    visual_enhancements: Optional["RelistListingVisualEnhancementsInput"] = Field(
        alias="visualEnhancements", default=None
    )
    "This object is used to enable or disable Bold Title or Gallery Plus listing upgrades, or to add, modify, or remove a Subtitle. Each of these listing upgrades will incur a small fee when the item is relisted.\n\n**Note**: Any listing upgrades set for the ended listing will carry over to the relisted listing and will incur fees upon relisting."


class RelistListingVariationImagesVaryByTraitInput(BaseModel):
    """This type is used to identify or modify the main trait by which SKUs within a multiple-SKU listing differ, and to provide image URLs demonstrating the variations of this trait for each item variation."""

    trait_name: str = Field(alias="traitName")
    "The trait name by which pictures of the item variations vary. The specified trait will be used to determine which images to display when a buyer selects a variation in the View Item page. For example, if the trait is `Color`, then a corresponding product image in the **traitValueImages** array will be displayed when that color is selected in the View Item page. The trait name specified here must be one of the variation traits specified in the **variationTraits** array.\n\n**Maximum length**: 65 characters."
    trait_value_images: list["RelistListingVariationTraitValueImageInput"] = Field(
        alias="traitValueImages"
    )
    "This array is used to provide an array of one or more image URLs for each available value of the trait. So, if the trait is `Color`, each of the available colors would be specified through the **traitValue** field, and then each color would have at least one image URL specified through the **traitImageUrls** array.\n\n**Note**: The full list of trait value images must be included in this array, and not just the ones that are being added."


class RelistListingVariationsInput(BaseModel):
    """This type is used to add or modify name-value pairs for the traits where each SKU within a multiple-variation listing differs, such as `Color` and `Size`. Each available color and each available size will be listed through the **variationTraits** array. If the listing featured t-shirts, each variation within that listing would have a unique color and size combination such as `Blue, Large`."""

    images_vary_by_trait: Optional["RelistListingVariationImagesVaryByTraitInput"] = (
        Field(alias="imagesVaryByTrait", default=None)
    )
    "This object identifies the main trait by which variations differ, and provides image URLs demonstrating the variations of this trait for each variation. For example, the varying trait may be `Color`, and image URLs would be provided showcasing the different color of each variation."
    variation_trait_renames: Optional[
        list["RelistListingVariationTraitRenameInput"]
    ] = Field(alias="variationTraitRenames", default=None)
    "This array is used to rename existing variation traits (such as `Size`) in place, without having to delete and recreate the variations or resend the full set of variation traits and values. Each array member identifies an existing trait through the **name** field and provides the new trait name through the **newName** field. For example, a trait named `Size` can be renamed to `EU Size`.\n\n**Note**: This field cannot be used in the same request as `variationTraits`.\n\n**Maximum number of trait renames**: 5"
    variation_traits: Optional[list["NameValuesPairInput"]] = Field(
        alias="variationTraits", default=None
    )
    "This array provides the names of the varying traits and the available values for each of these traits. For example, one trait might be `Color`, and all of the available colors would be specified in the corresponding **values** array. Another trait might be `Size`, and all of the available sizes would be specified in the corresponding **values** array. If the multiple-SKU listing has two varying traits such as `Color` and `Size`, each variation would have a different combination of each of these traits, such as a `Large, Red` shirt.\n\nThe [getItemAspectsForCategory](https://developer.ebay.com/api-docs/commerce/taxonomy/resources/category_tree/methods/getItemAspectsForCategory) method of the **Taxonomy API** can be used to retrieve aspects that are optional, recommended or required for a specific category. The  [fetchItemAspects](https://developer.ebay.com/api-docs/commerce/taxonomy/resources/category_tree/methods/fetchItemAspects) method in the **Taxonomy API** works similarly but is processed asynchronously and provides optional, recommended or required aspects every leaf category on an eBay marketplace. The [fetchItemAspects](https://developer.ebay.com/api-docs/commerce/taxonomy/resources/category_tree/methods/fetchItemAspects) method can be paired up with the **Taxonomy SDK** to help maintain an up-to-date list of aspects for each leaf category.\n\n**Note**: The full list of all variation traits and values must be included in this array, and not just the ones that are being added.\n\n**Maximum number of traits**: 5\n**Maximum values per trait**: 50\n**Maximum length of each trait name and value**: 65 characters"


class RelistListingVariationTraitRenameInput(BaseModel):
    """This type is used to identify an existing variation trait by its name and rename it through the **newName** field."""

    name: str
    "Existing variation trait name to match on the listing.\n\n**Maximum length**: 65 characters"
    new_name: Optional[str] = Field(alias="newName", default=None)
    "The new name for the trait. For example, if the existing trait **name** is `Size`, this value could be `EU Size`.\n\n**Note**: Specify this field to rename the trait. If it is omitted, the trait name is not changed.\n\n**Maximum length**: 65 characters"


class RelistListingVariationTraitValueImageInput(BaseModel):
    """This type is used to provide an array of one or more image URLs for each available value of the trait. So, if the trait is `Color`, each of the available colors would be specified through the **traitValue** field, and then each color would have at least one image URL specified through the **traitImageUrls** array."""

    trait_image_urls: list[str] = Field(alias="traitImageUrls")
    "An array of one or more images that demonstrate the corresponding **traitValue**. For example, if the **traitName** is `Color` and the **traitValue** is `Red`, the image(s) would show a red variation of the product. Depending on the product, one image per variation may be enough, but multiple images may be specified for each **traitValue**. For example, it is possible that a seller would want to show the front and back of each shirt in each color.\n\n**Note**: The full list of image URLs must be included in this array, and not just the ones that are being added.\n\n**Note**: All images, whether they are hosted by eBay Picture Server (EPS) or self-hosted, must comply with eBay picture requirements. eBay Picture Server (EPS) and self-hosted picture URLs should not be mixed, and all URLs must use 'https' and not 'http'.\n\n**Maximum number of images per trait value**: 12."
    trait_value: str = Field(alias="traitValue")
    "The trait value of the corresponding image(s) in the **traitImageUrls** array. If the **traitName** is `Color`, values in this field may include *Red*, *Blue*, *Green*, etc. At least one of the variations within the multiple-SKU listing must have this value.\n\n**Maximum length**: 65 characters."


class RelistListingVisualEnhancementsInput(BaseModel):
    """This type is used to enable or disable Bold Title or Gallery Plus listing upgrades, or to add, modify, or remove a Subtitle. Each of these listing upgrades will incur a small fee."""

    bold_title: Optional[bool] = Field(alias="boldTitle", default=None)
    "This field is used to enable or disable the Bold Title listing upgrade. With this upgrade, the listing title will be in boldface type in search results for greater visibility.\n\n**Note**: This feature cannot be enabled for a motor vehicle listing as motor vehicle listing titles are automatically generated by eBay based on Year, Make, Model, and other aspects of the vehicle such as engine type and trim."
    gallery_plus: Optional[bool] = Field(alias="galleryPlus", default=None)
    "This field is used to enable or disable the Gallery Plus feature. With Gallery Plus, a larger gallery image of the item is displayed in search results.\n\n**Note**: This feature cannot be enabled for a motor vehicle listing."
    subtitle: Optional[str] = None
    "This field is used to add or modify a customized subtitle for the listing. By using a subtitle, more keywords can be provided and search results may be improved.\n\n**Note**: If this field is included, the text in this field will overwrite the current subtitle if one is defined for the listing.\n\n**Maximum length**: 55 characters."


class RelistShippingBusinessPolicyInput(BaseModel):
    """This type is used to add or modify a domestic return policy or an international return policy (if the seller ships internationally) that is to be used for the listing. This object also has a **businessPolicyId** field that is used to associate a return business policy with the listing, and that must be used instead of the other fields in this object if the seller's account is opted into business policies."""

    business_policy_id: str = Field(alias="businessPolicyId")
    "This field is used to specify a fulfillment business policy to use for the listing. If this field is used, none of the other fields in this object should be used since all shipping settings are configured in the business policy instead. The [getFulfillmentPolicies](https://developer.ebay.com/api-docs/sell/account/resources/fulfillment_policy/methods/getFulfillmentPolicies) method can be used to retrieve all fulfillment business policies defined for a seller on an eBay marketplace."
    override_shipping_options: Optional[
        list["RelistListingOverrideShippingOptionInput"]
    ] = Field(alias="overrideShippingOptions", default=None)
    "This array is used to override the shipping costs for one or more shipping service options defined in the fulfillment terms being used for the listing."


class RemoveFromWatchListInput(BaseModel):
    """The base input type for the **removeFromWatchList** mutation."""

    items_to_remove: list["WatchListEntryToRemove"] = Field(alias="itemsToRemove")
    "An array of items to be removed from the user's Watchlist.\n\n**Note**: This array must contain at least one item."


class RequestPurchaseQuoteInput(BaseModel):
    """This input is used by buyer to request a purchase quote when using the **requestPurchaseQuote** mutation."""

    line_items: list["PurchaseQuoteItemInput"] = Field(alias="lineItems")
    "This array is used to provide two or more item commitment identifiers that will become a part of the requested purchase quote. A comma is used as a delimiter for each item commitment identifier."
    message_to_seller: Optional[str] = Field(alias="messageToSeller", default=None)
    "This field allows the buyer to provide a custom message to the seller regarding the purchase quote being requested.\n\n**Maximum length**: 512 characters"
    shipping_address: Optional["AddressInput"] = Field(
        alias="shippingAddress", default=None
    )
    "This object is used to provide an alternative shipping address to use if the buyer wishes that the items be sent to this address instead of the buyer's shipping address on file with eBay."


class ReturnItemCategoryConditionInput(BaseModel):
    """This input type defines the leaf categories applicable to an automation return rule template.
    - specify categories by their ID
    - duplicate category IDs are not allowed"""

    category_ids: list[str] = Field(alias="categoryIds")
    "A list of leaf category IDs to which the rule applies. Constraints:\n- they must be eBay leaf category IDs\n- a maximum of 20 category IDs can be specified\n- IDs must be unique"


class ReturnItemLocationCountryConditionInput(BaseModel):
    """This input type defines the item location countries applicable for an automation return rule template:
    - specify countries using their codes.
    - duplicate country codes are not allowed."""

    item_location_countries: list[CountryAlpha2Code] = Field(
        alias="itemLocationCountries"
    )
    "The list of countries in which the seller will apply a return rule based on item condition."


class ReturnLabelTrackingInput(BaseModel):
    """This type is used to provide the carrier and tracking information for the return shipment label that has been sent."""

    label_sent_at: Optional[str] = Field(alias="labelSentAt", default=None)
    "The date when the return shipment label was sent to the buyer. If this optional field is not provided, the current date will be used as the label sent date."
    shipping_carrier: "ReturnShippingCarrierInput" = Field(alias="shippingCarrier")
    "The standardized carrier details (for example, UPS, USPS, FEDEX) for the return shipment. It is not nullable, but the entire object may be omitted if tracking info is unavailable."
    tracking_number: str = Field(alias="trackingNumber")
    "The tracking number for the return shipment."


class ReturnLineItemRefundWithholdInput(BaseModel):
    """This input type specifies the line-item level refund withholds for the return."""

    return_line_item_id: str = Field(alias="returnLineItemId")
    "The identifier of the return line item for which the refund withholds are being applied."
    withhold_percentage_on_item_price: int = Field(
        alias="withholdPercentageOnItemPrice", default=0
    )
    "The percentage (1–99) to withhold from the refundable item price. The maximum allowed percentage is determined by the applicable return refund policy."
    withhold_return_refund_reason: list[WithholdReturnRefundReasonInput] = Field(
        alias="withholdReturnRefundReason"
    )
    "The reason withholding was applied to the refund amount for the return line item. This is to provide context on why the refund amount is being withheld."
    withhold_shipping_cost_from_refund: bool = Field(
        alias="withholdShippingCostFromRefund", default=False
    )
    "If `true`, the shipping cost is withheld from the refund for this line item. Withholding of shipping cost is subject to the return refund policy and may not be permitted if the policy requires shipping costs to be refunded."


class ReturnListingGroupConditionInput(BaseModel):
    """This input type defines a group containing multiple listings to which the return automation rule applies."""

    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")
    "This field specifies the unique identifier of the listing group used by this condition in an automation return rule template.\n\n**Note**: Only one listing group can be specified per condition."


class ReturnReasonConditionInput(BaseModel):
    """This input type defines the return reasons applicable to an automation return rule template."""

    return_reasons: list[ReturnReasonInput] = Field(alias="returnReasons")
    "A list of one or more return reasons configured for an automation return rule template."


class ReturnRefundRangeConditionInput(BaseModel):
    """This input type defines the refund range applicable for an automation return rule template:
    - if a minimum and maximum are both provided, minimum must be less than or equal to maximum
    - if only maximum is provided, the range is `0` to maximum
    - negative values will not be accepted
    - values are set in currency of listing marketplace"""

    max_amount_in_listing_currency: str = Field(alias="maxAmountInListingCurrency")
    "The maximum refund amount in currency of listing marketplace."
    min_amount_in_listing_currency: Optional[str] = Field(
        alias="minAmountInListingCurrency", default=0
    )
    "The minimum refund amount in currency of listing marketplace. The currency for minimum and maximum must be the same.\n\n**Note**: A value of `0.0` indicates no minimum.\n\n**Default**: `0.0`"


class ReturnRuleConditionInput(BaseModel):
    """This input type specifies one return rule condition."""

    category_condition: Optional["ReturnItemCategoryConditionInput"] = Field(
        alias="categoryCondition", default=None
    )
    "This object defines return category conditions.\n\n**Note**: Multiple categories can be included in a single condition."
    item_location_countries_condition: Optional[
        "ReturnItemLocationCountryConditionInput"
    ] = Field(alias="itemLocationCountriesCondition", default=None)
    "This object is used to configure the countries that the return rule applies to."
    listing_group_condition: Optional["ReturnListingGroupConditionInput"] = Field(
        alias="listingGroupCondition", default=None
    )
    "The return rule listing group that the return rule applies to.\n\n**Note**: Only one listing group can be specified per condition."
    refund_range_condition: Optional["ReturnRefundRangeConditionInput"] = Field(
        alias="refundRangeCondition", default=None
    )
    "The return refund amount range applicable to the rule condition is applied in this object."
    return_reason_condition: Optional["ReturnReasonConditionInput"] = Field(
        alias="returnReasonCondition", default=None
    )
    "This object defines the return reason conditions.\n\n**Note**: Multiple reasons can be included in a single condition."
    return_shipment_origin_countries_condition: Optional[
        "ReturnShipmentOriginCountryConditionInput"
    ] = Field(alias="returnShipmentOriginCountriesCondition", default=None)
    "This object defines the countries where returns will be accepted from if the return request matches the return rule."


class ReturnRuleConditionSetInput(BaseModel):
    """This input type defines the business condition to be evaluated for an automation return rule. Presently, conditions are combined using a logical **AND**, meaning an item must satisfy every conditions you provided to be included."""

    operator: ReturnRuleLogicalOperator
    "This enumerated value provides the logical operator to combine the conditions."
    rule_conditions: list["ReturnRuleConditionInput"] = Field(alias="ruleConditions")
    "The conditions to be evaluated."


class ReturnShipmentLabelInput(BaseModel):
    """This type is used to provide the return shipment label information when a label has not been automatically selected by eBay."""

    document_id: str = Field(alias="documentId")
    "The unique identifier for the uploaded return shipment label."
    shipping_carrier: "ReturnShippingCarrierInput" = Field(alias="shippingCarrier")
    "The standardized carrier details (for example, UPS, USPS, FEDEX) for the return shipment. It is not nullable, but the entire object may be omitted if tracking information is unavailable."
    tracking_number: Optional[str] = Field(alias="trackingNumber", default=None)
    "The carrier-assigned tracking ID for the return shipment. This optional field is present only when the shipment uses a tracked shipping carrier."


class ReturnShipmentOriginCountryConditionInput(BaseModel):
    """The type of an automation return rule template for return from countries which are applicable for the rule."""

    return_shipment_origin_countries: list[CountryAlpha2Code] = Field(
        alias="returnShipmentOriginCountries"
    )
    "The country code in ISO format. Example `US` for United States."


class ReturnShippingCarrierInput(BaseModel):
    """This input type specifies the shipping carrier for return fulfillment, including the eBay-standard carrier code and, when applicable, the name of an unsupported carrier."""

    carrier_code: str = Field(alias="carrierCode")
    'The eBay-standard carrier code for the shipping carrier which must match one of the supported eBay carrier codes for the marketplace. Use the special value `UNSUPPORTED` if the carrier is not supported or recognized by eBay for the marketplace. For unsupported carriers, provide the carrier name in the **unsupportedCarrierName** field.\n\n**Note**: Use the **Metadata API** <a href=\\"https://developer.ebay.com/api-docs/sell/metadata/resources/shipping:marketplace/methods/getShippingCarriers\\" target=\\"_blank\\">getShippingCarriers</a> method to retrieve **shippingCarrier** codes for an eBay marketplace.'
    unsupported_carrier_name: Optional[str] = Field(
        alias="unsupportedCarrierName", default=None
    )
    "The carrier name as provided by the user when the carrier is not recognized by eBay Marketplace. This optional field is only applicable when `carrierCode` is set to `UNSUPPORTED`."


class ReturnToAddressRouteInput(BaseModel):
    """This input type selects the return address routing strategy."""

    address_id: Optional[str] = Field(alias="addressId", default=None)
    "These address IDs can be retrieved from **eligibleReturnAddresses** field in **SellerReturnPreferences.returnResponseRules**.\n\n**Note**: This field is required when address routing strategy is `RETURN_TO_SPECIFIC_ADDRESS`."
    return_to_address_routing_strategy: ReturnToAddressRoutingStrategyInput = Field(
        alias="returnToAddressRoutingStrategy"
    )
    "The address routing option for returns."


class RmaPreferenceInput(BaseModel):
    """This input type configures the seller's Return Merchandise Authorization (RMA) Preference."""

    preference_status: ReturnPreferenceStatus = Field(alias="preferenceStatus")
    "The status of the RMA preference for returns."


class SecondChanceListingTermsInput(BaseModel):
    """This type is used to set the price and duration of the Second Chance Offer."""

    fixed_price: Optional[str] = Field(alias="fixedPrice", default=None)
    "This field is only applicable for auctions involving motor vehicles or other high-priced items where the Reserve Price was never met and there was no winning bidder. Otherwise, the Second Chance listing price automatically defaults to the recipient user's highest bid during the ending auction and this field should not be included."
    listing_duration: SecondChanceListingDurationInDays = Field(alias="listingDuration")
    "This field sets the length of time (in days) that the Second Chance listing will be available to the recipient. The supported values are `DAYS_1`, `DAYS_3`, `DAYS_5`, and `DAYS_7`"


class SellerActiveListingSearchFilterInput(BaseModel):
    """Filter criteria to apply when searching for a seller's active listings. When multiple filters are included, they are combined using a logical `AND` operation.

    **Example:** Specify the following filters to return active auction listings in the US or UK marketplace with the specified listing IDs:
    ```
    {
    listingIds: ['123', '456']            # Results must match one of these IDs
    marketplaces: [EBAY_US, EBAY_GB]      # AND be in one of these marketplaces
    formatType: AUCTION                   # AND be auction format
    }
    ```
    This filter combination returns listings with (listingId IN [123,456]) **AND** (marketplace IN [EBAY_US,EBAY_GB]) **AND** (formatType=AUCTION)."""

    end_at_range: Optional["SellerListingDateTimeRangeInput"] = Field(
        alias="endAtRange", default=None
    )
    "Filter seller listings to return those listing that ended within a specified date/time range. This filter requires both `startAt` and `endAt` values be specified, and returns those seller listings that ended between the specified `startAt` date/time (inclusive) and `endAt` date/time (inclusive).\n- If a `startAt` value or `endAt` value is omitted `BAD_INPUT_VALUE` is returned.\n- If both `startAt` and `endAt` values are omitted, no date-range filtering is applied."
    format_type: Optional[ListingFormatType] = Field(alias="formatType", default=None)
    "Filter seller listings by their listing format type. Refer to `ListingFormatType` for supported values."
    listing_ids: Optional[list[str]] = Field(alias="listingIds", default=None)
    "Filter seller listings by their listing IDs. When multiple listing ID values are provided, they are combined using a logical `OR` operation.\n\n**Note**: The maximum number of returned listings is 200. If more than 200 listings are identified `BAD_INPUT_VALUE` is returned."
    marketplaces: Optional[list[ListingMarketplace]] = None
    "Filter seller listings by the eBay marketplace(s) in which the listings are created (e.g., EBAY_US, EBAY_GB, EBAY_DE). Refer to `ListingMarketplace` for a complete list of supported enumeration values.\n\nWhen multiple marketplaces are provided, they are combined using a logical `OR` operation. For example. `marketplaces [EBAY_US, EBAY_GB]` returns listings from the US **OR** UK marketplace."
    modified_at_range: Optional["SellerListingDateTimeRangeInput"] = Field(
        alias="modifiedAtRange", default=None
    )
    "Filter seller listings to return those listings that were modified within a specified date/time range. This filter requires both `startAt` and `endAt` values be specified, and returns those seller listings that have been modified between the specified `startAt` date/time (inclusive) and `endAt` date/time (inclusive).\n- If a `startAt` value or `endAt` value is omitted `BAD_INPUT_VALUE` is returned.\n- If both `startAt` and `endAt` values are omitted, no date-range filtering is applied."
    on_hold: Optional[bool] = Field(alias="onHold", default=None)
    "Filter active listings by whether the listing is considered On Hold. When a listing is removed due to\na policy or legal violation, the listing is placed into an on-hold state for the duration of the\nappeals window.\n- `true` — return only active listings that are currently on hold.\n- `false` — return only active listings that are not on hold.\n- `null` / omitted — no hold-status filtering is applied; listings in both states are returned."
    price_range: Optional["SellerListingPriceRangeInput"] = Field(
        alias="priceRange", default=None
    )
    "Filter seller listings by their current listing price.\nBoth `minPrice` and `maxPrice` are optional — omitting one creates an open-ended range.\n\n**Auction listings:** The price range filter is applied to the current highest bid price if bids exist. If no bids have been placed, the starting bid price is used instead. The Buy It Now price is not considered.\n\n**Note:** Currency conversion is not applied. Prices across all currencies are compared by numeric value only. Use this filter in combination with the `marketplaces` filter when listings span multiple marketplaces to avoid inconsistent results due to currency differences."
    primary_category_ids: Optional[list[str]] = Field(
        alias="primaryCategoryIds", default=None
    )
    "Filter seller listings by their primary category ID. When multiple category ids are provided, they are combined using a logical `OR` operation.\n\n**Note**: The maximum number of returned listings is 50. If more than 50 listings are identified `BAD_INPUT_VALUE` is returned."
    skus: Optional[list[str]] = None
    'Filter seller listings by Stock Keeping Unit (SKU) values. An SKU is a seller-defined identifier that can be assigned when listing an item using **AddItem** and related calls. eBay preserves SKUs for items allowing users to access them before and after order line items are created.\n\nWhen multiple SKU values are provided, they are combined using a logical `OR` operation. For example, filtering seller listings using `skus ["SKU-1", "SKU-2"]` returns listings that exactly match SKU-1 **OR** SKU-2.\n\n**Notes**:\n- SKU filter values are case-sensitive and must match an item\'s SKU exactly.\n- A single SKU may match multiple listings; SKUs are not required to be unique.\n- This filter returns all listings where the SKU exactly matches any value in the array.\n- The maximum number of returned listings is 200. If more than 200 listings are identified `BAD_INPUT_VALUE` is returned.\n\n**Maximum filter length:** 50 characters. If more than 50 characters are specified `BAD_INPUT_VALUE` is returned.'
    start_at_range: Optional["SellerListingDateTimeRangeInput"] = Field(
        alias="startAtRange", default=None
    )
    "Filter seller listings to return those listing that became active within a specified date/time range. This filter requires both `startAt` and `endAt` values be specified, and returns those seller listings that became active between the specified `startAt` date/time (inclusive) and `endAt` date/time (inclusive).\n- If a `startAt` value or `endAt` value is omitted `BAD_INPUT_VALUE` is returned.\n- If both `startAt` and `endAt` values are omitted, no date-range filtering is applied."


class SellerActiveListingSearchInput(BaseModel):
    """This input type specifies criteria to apply when searching for a seller's active listings. It is strongly recommended that criteria be specified in order to limit the number of listings returned. If no criteria are specified, the search will require more time and the request may timeout."""

    filters: Optional["SellerActiveListingSearchFilterInput"] = None
    "The filter(s) to apply when searching for a seller's active listings."
    pagination: Optional["PaginationInput"] = None
    "Pagination information to control the number of listings returned, the number of pages of data to return, and the starting point.\n- The maximum number of pages of data to be returned is 200.\n- The maximum number of listings that can be retrieved is 50,000.\n\nTo retrieve more than 50,000 records, apply additional filters to narrow the search or use date range filters to segment the queries.\n\n**Default Values**:\n- maxPageSize: 5\n- pageIndex: 0 (zero-indexed)\n\n**Constraints**:\n- maxPageSize <= 200\n- (maxPageSize * (pageIndex + 1)) <= 50,000\n\nExceeding the above limit returns a `BAD_INPUT_VALUE` error in the response."
    sort: Optional["SellerListingSortField"] = None
    "Sort field and sort order to be applied to the search results. If not specified, by default the results will be sorted in ascending order by their respective `START_TIME`."


class SellerContractCancellationsInput(BaseModel):
    """This input type defines the payload for the **sellerContractCancellations** query, which searches for contract cancellations."""

    initial_page: Optional["ContractCancellationInitialPageInput"] = Field(
        alias="initialPage", default=None
    )
    "Use This object to provide the filter and sorting parameters for retrieving the first page of results. Call using this field first to obtain a cursor before making any pagination requests.\n\n**Note**: Do not use both this field and `cursor` in a single request."
    page_info: Optional["PageInfoInput"] = Field(alias="pageInfo", default=None)
    "Use This object to provide the maximum page size and the cursor parameters for fetching additional (subsequent) pages of results. Use after returning the first page at least once.\n\nThe filter and sorting parameters use the same filters and sorting as the initial request (**OrderReturnInitialPageInput** parameters in a previous **initialPage** request). This object requires the opaque `cursor` returned in **Pagination.nextCursor** or **Pagination.previousCursor**.\n\n**Note**: Do not use both this field and the `initialPage` field in a single request. Call using **initialPage** before calling using **cursor**."


class SellerEndedListingSearchFilterInput(BaseModel):
    """Filter criteria to apply when searching for a seller's ended listings. When multiple filters are included, they are combined using a logical `AND` operation.

    **Example:** Specify the following filters to return fixed price listings in the US or CA marketplace with the specified listing IDs that have already ended:
    ```
    {
    listingIds: ['123', '456"]            # Results must match one of these IDs
    marketplaces: [EBAY_US, EBAY_CA]      # AND be in one of these marketplaces
    formatType: FIXED_PRICE               # AND be fixed price format type
    }
    ```
    This filter combination returns listings with (listingId IN [123,456]) **AND** (marketplace IN [EBAY_US, EBAY_CA]) **AND** (formatType=FIXED_PRICE)."""

    end_at_range: Optional["SellerListingDateTimeRangeInput"] = Field(
        alias="endAtRange", default=None
    )
    "Filter seller listings to return those listing that ended within a specified date/time range. This filter requires both `startAt` and `endAt` values be specified, and returns those seller listings that ended between the specified `startAt` date/time (inclusive) and `endAt` date/time (inclusive).\n- If a `startAt` value or `endAt` value is omitted `BAD_INPUT_VALUE` is returned.\n- If both `startAt` and `endAt` values are omitted, no date-range filtering is applied."
    format_type: Optional[ListingFormatType] = Field(alias="formatType", default=None)
    "Filter seller listings by their listing format type. Refer to `ListingFormatType` for supported values."
    listing_ids: Optional[list[str]] = Field(alias="listingIds", default=None)
    "Filter seller listings by their listing IDs. When multiple listing ID values are provided, they are combined using a logical `OR` operation.\n\n**Note**: The maximum number of returned listings is 200. If more than 200 listings are identified `BAD_INPUT_VALUE` is returned."
    marketplaces: Optional[list[ListingMarketplace]] = None
    "Filter seller listings by the eBay marketplace(s) in which the listings are created (e.g., EBAY_US, EBAY_GB, EBAY_DE). Refer to `ListingMarketplace` for a complete list of supported enumeration values.\n\nWhen multiple marketplaces are provided, they are combined using a logical `OR` operation. For example. `marketplaces [EBAY_US, EBAY_GB]` returns listings from the US **OR** UK marketplace."
    modified_at_range: Optional["SellerListingDateTimeRangeInput"] = Field(
        alias="modifiedAtRange", default=None
    )
    "Filter seller listings to return those listings that were modified within a specified date/time range. This filter requires both `startAt` and `endAt` values be specified, and returns those seller listings that have been modified between the specified `startAt` date/time (inclusive) and `endAt` date/time (inclusive).\n- If a `startAt` value or `endAt` value is omitted `BAD_INPUT_VALUE` is returned.\n- If both `startAt` and `endAt` values are omitted, no date-range filtering is applied."
    on_hold: Optional[bool] = Field(alias="onHold", default=None)
    "Filter ended listings by whether the listing is considered On Hold. When a listing is removed due to\na policy or legal violation, the listing is placed into an on-hold state for the duration of the\nappeals window.\n- `true` — return only ended listings that are currently on hold.\n- `false` — return only ended listings that are not on hold.\n- `null` / omitted — no hold-status filtering is applied; listings in both states are returned."
    primary_category_ids: Optional[list[str]] = Field(
        alias="primaryCategoryIds", default=None
    )
    "Filter seller listings by their primary category ID. When multiple category ids are provided, they are combined using a logical `OR` operation.\n\n**Note**: The maximum number of returned listings is 50. If more than 50 listings are identified `BAD_INPUT_VALUE` is returned."
    skus: Optional[list[str]] = None
    'Filter seller listings by Stock Keeping Unit (SKU) values. An SKU is a seller-defined identifier that can be assigned when listing an item using **AddItem** and related calls. eBay preserves SKUs for items allowing users to access them before and after order line items are created.\n\nWhen multiple SKU values are provided, they are combined using a logical `OR` operation. For example, filtering seller listings using `skus ["SKU-1", "SKU-2"]` returns listings that exactly match SKU-1 **OR** SKU-2.\n\n**Notes**:\n- SKU filter values are case-sensitive and must match an item\'s SKU exactly.\n- A single SKU may match multiple listings; SKUs are not required to be unique.\n- This filter returns all listings where the SKU exactly matches any value in the array.\n- The maximum number of returned listings is 200. If more than 200 listings are identified `BAD_INPUT_VALUE` is returned.\n\n**Maximum filter length:** 50 characters. If more than 50 characters are specified `BAD_INPUT_VALUE` is returned.'
    start_at_range: Optional["SellerListingDateTimeRangeInput"] = Field(
        alias="startAtRange", default=None
    )
    "Filter seller listings to return those listing that became active within a specified date/time range. This filter requires both `startAt` and `endAt` values be specified, and returns those seller listings that became active between the specified `startAt` date/time (inclusive) and `endAt` date/time (inclusive).\n- If a `startAt` value or `endAt` value is omitted `BAD_INPUT_VALUE` is returned.\n- If both `startAt` and `endAt` values are omitted, no date-range filtering is applied."


class SellerEndedListingSearchInput(BaseModel):
    """This input type specifies the criteria to apply when searching for a seller's ended listings. It is strongly recommended that criteria be specified in order to limit the number of listings returned. If no criteria are specified, the search will require more time and the request may timeout."""

    filters: Optional["SellerEndedListingSearchFilterInput"] = None
    "The filters to apply when searching for a seller's listings that have ended."
    pagination: Optional["PaginationInput"] = None
    "Pagination information to control the number of listings returned, the number of pages of data to return, and the starting point.\n- The maximum number of pages of data to be returned is 200.\n- The maximum number of listings that can be retrieved is 50,000.\n\nTo retrieve more than 50,000 records, apply additional filters to narrow the search or use date range filters to segment the queries.\n\n**Default Values**:\n- maxPageSize: 5\n- pageIndex: 0 (zero-indexed)\n\n**Constraints**:\n- maxPageSize <= 200\n- (maxPageSize * (pageIndex + 1)) <= 50,000\n\nExceeding the above limit returns a `BAD_INPUT_VALUE` error in the response."
    sort: Optional["SellerListingSortField"] = None
    "Sort field and sort order to be applied to the search results. If not specified, by default the results will be sorted in ascending order by their respective `START_TIME`."


class SellerListingDateTimeRangeInput(BaseModel):
    """This input type specifies the date range for which a list of the seller's listings is being requested."""

    end_at: str = Field(alias="endAt")
    "Specifies the end date, expressed in ISO 8601 format, of the date range for which a list of the seller's listings is being requested.\n\n**Format**: YYYY-MM-DDTHH:MM:SS.SSSZ\n\n**Example:** 2025-10-04T19:09:02.768Z"
    start_at: str = Field(alias="startAt")
    "Specifies the starting date, expressed in ISO 8601 format, of the date range for which a list of the seller's listings is being requested.\n\n**Format**: YYYY-MM-DDTHH:MM:SS.SSSZ\n\n**Example:** 2025-09-04T19:09:02.768Z"


class SellerListingInput(BaseModel):
    """This type is used to identify a listing to retrieve in the **sellerListings** query."""

    items_filter: Optional[list["SellerListingItemsSelectionInput"]] = Field(
        alias="itemsFilter", default=None
    )
    "This optional field allows a user to specify a specific item within a multiple-SKU listing to retrieve.\n- If omitted, all items in the listing are returned.\n- If the provided SKU value does not match any items in the listing, an empty items list is returned."
    listing_id: str = Field(alias="listingId")
    "The unique identifier of the listing."


class SellerListingItemsSelectionInput(BaseModel):
    """This input type allows a user to specify a specific item within a multiple-SKU listing to retrieve. This type is only applicable for multiple-SKU listings."""

    sku: Optional[str] = None
    "This field is used to specify which item in the multiple-SKU listing to retrieve by including the item's SKU value.\n\n**Note**: This field applies only to multiple-SKU listings."


class SellerListingPriceRangeInput(BaseModel):
    """Price range filter criteria for a seller's listing search."""

    max_price: Optional[str] = Field(alias="maxPrice", default=None)
    "Maximum listing price (inclusive). If not specified, no upper price bound is applied."
    min_price: Optional[str] = Field(alias="minPrice", default=None)
    "Minimum listing price (inclusive). If not specified, no lower price bound is applied."


class SellerListingsInput(BaseModel):
    """This type is used to pass in listing ID values for the **sellerListings** query."""

    listings: list["SellerListingInput"]
    "This array is used to pass in the unique identifiers of the listings to retrieve.\n\n**Note**: Only one listing ID may be provided per **sellerListings** call. If more than one listing ID is submitted, a **ListingIdsMaxLimitError** (`LSTNG_LISTING_IDS_TOO_MANY`) is returned with a `maxAllowed` value of `1`."


class SellerListingSortField(BaseModel):
    """This type is used to specify sort criteria and sort order for the requested listings."""

    field: SellerListingSortFieldEnum
    "This enumeration value specifies the criteria on which listings are to be sorted."
    sort_order: Optional[SortOrder] = Field(alias="sortOrder", default=SortOrder.ASC)
    "This enumeration value specifies if listings will be returned in ascending or descending order based on the specified `field` criteria.\n\n**Default Value**: ASC"


class SellerNegotiationHistoryInput(BaseModel):
    """The base request type for the **sellerNegotiationHistory** query. This type is used to define the filters for the response payload."""

    filters: Optional["NegotiationHistoryFilters"] = None
    "This object can be used to specify the filters used for retrieving a seller's negotiation history. If This object is omitted, the following default filters will be used:\n- Time window: last **90 days** by most-recent activity\n- Recent negotiation status: **ACTIONABLE**\n- Initiator: **BUYER**"


class SellerOrderInquiriesInput(BaseModel):
    """This input used to search for order inquiries based on specific criteria.
    - Do not provide both **initialPage** and **pageInfo**; they are mutually exclusive.
    - If **maxPageSize** is < `1` or > `100`, the server defaults to `20` (no error).
    - If **pageCursor** is malformed or expired, an empty result is returned.
    - When using **pageInfo**, filters and sorting must match the initial request, or the server will return an empty result."""

    initial_page: Optional["OrderInquiryInitialPageInput"] = Field(
        alias="initialPage", default=None
    )
    "The parameters for the **first page** of a query request.\n\n**Note**: This object cannot be used together with **cursor**."
    page_info: Optional["PageInfoInput"] = Field(alias="pageInfo", default=None)
    "The parameters for fetching a **subsequent page** of results. This object requires the opaque **cursor** (returned in **Pagination.nextCursor** or `Pagination.previousCursor**). This object must use the same filters and sorting as the initial request.\n\n**Note**: This object cannot be used together with **initialPage**."


class SellerOrderReturnsInput(BaseModel):
    """This input type defines the payload for the **sellerOrderReturns** query. This type supports an initial, filtered query and cursor-based pagination for subsequent pages. Use either **initialPage** or **pagination** in a single request, but not both."""

    initial_page: Optional["OrderReturnInitialPageInput"] = Field(
        alias="initialPage", default=None
    )
    "Use this object to provide the filter and sorting parameters for retrieving the first page of results. Call using this field first to obtain a cursor before making any pagination requests.\n\n**Note**: Do not use both this field and `cursor` in a single request."
    pagination: Optional["PageInfoInput"] = None
    "Use this object to provide the maximum page size and the cursor parameters for fetching additional (subsequent) pages of results. Use after returning the first page at least once.\n\nThe filter and sorting parameters use the same filters and sorting as the initial request (**OrderReturnInitialPageInput** parameters in a previous **initialPage** request). This object requires the opaque `cursor` returned in **Pagination.nextCursor** or **Pagination.previousCursor**.\n\n**Note**: Do not use both this field and the `initialPage` field in a single request. Call using **initialPage** before calling using **cursor**."


class SellerReturnPreferenceInput(BaseModel):
    """This input type defines the payload for the **sellerReturnPreference** query, which indicates the marketplaces for a seller's return preferences operations (retrieve or publish)."""

    listing_marketplace: ListingMarketplace = Field(
        alias="listingMarketplace", default=ListingMarketplace.EBAY_US
    )
    "This enumerated value indicates the Marketplace. If omitted, the default value is used.\n\n**Default**: `EBAY_US`"


class SellerScheduledListingSearchFilterInput(BaseModel):
    """Filter criteria to apply when searching for a seller's scheduled listings. When multiple filters are included, they are combined using a logical `AND` operation.

    **Example:** Specify the following filters to return scheduled auction listings in the US or UK marketplace with the specified listing IDs:
    ```
    {
    listingIds: ["123", "456"]            # Results must match one of these IDs
    marketplaces: [EBAY_US, EBAY_GB]      # AND be in one of these marketplaces
    formatType: AUCTION                   # AND be auction format type
    ```
    }
    This filter combination returns listings with (listingId IN [123,456]) **AND** (marketplace IN [EBAY_US, EBAY_GB]) **AND** (formatType=AUCTION)."""

    format_type: Optional[ListingFormatType] = Field(alias="formatType", default=None)
    "Filter seller listings by their listing format type. Refer to `ListingFormatType` for supported values."
    listing_ids: Optional[list[str]] = Field(alias="listingIds", default=None)
    "Filter seller listings by their listing IDs. When multiple listing ID values are provided, they are combined using a logical `OR` operation.\n\n**Note**: The maximum number of returned listings is 200. If more than 200 listings are identified `BAD_INPUT_VALUE` is returned."
    marketplaces: Optional[list[ListingMarketplace]] = None
    "Filter seller listings by the eBay marketplace(s) in which the listings are created (e.g., EBAY_US, EBAY_GB, EBAY_DE). Refer to `ListingMarketplace` for a complete list of supported enumeration values.\n\nWhen multiple marketplaces are provided, they are combined using a logical `OR` operation. For example. `marketplaces [EBAY_US, EBAY_GB]` returns listings from the US **OR** UK marketplace."
    modified_at_range: Optional["SellerListingDateTimeRangeInput"] = Field(
        alias="modifiedAtRange", default=None
    )
    "Filter seller listings to return those listings that were modified within a specified date/time range. This filter requires both `startAt` and `endAt` values be specified, and returns those seller listings that have been modified between the specified `startAt` date/time (inclusive) and `endAt` date/time (inclusive).\n- If a `startAt` value or `endAt` value is omitted `BAD_INPUT_VALUE` is returned.\n- If both `startAt` and `endAt` values are omitted, no date range filtering is applied."
    on_hold: Optional[bool] = Field(alias="onHold", default=None)
    "Filter scheduled listings by whether the listing is considered On Hold. When a listing is removed due to\na policy or legal violation, the listing is placed into an on-hold state for the duration of the\nappeals window.\n- `true` — return only scheduled listings that are currently on hold.\n- `false` — return only scheduled listings that are not on hold.\n- `null` / omitted — no hold-status filtering is applied; listings in both states are returned."
    primary_category_ids: Optional[list[str]] = Field(
        alias="primaryCategoryIds", default=None
    )
    "Filter seller listings by their primary category ID. When multiple category ids are provided, they are combined using a logical `OR` operation.\n\n**Note**: The maximum number of returned listings is 50. If more than 50 listings are identified `BAD_INPUT_VALUE` is returned."
    skus: Optional[list[str]] = None
    'Filter seller listings by Stock Keeping Unit (SKU) values. An SKU is a seller-defined identifier that can be assigned when listing an item using **AddItem** and related calls. eBay preserves SKUs for items allowing users to access them before and after order line items are created.\n\nWhen multiple SKU values are provided, they are combined using a logical `OR` operation. For example, filtering seller listings using `skus ["SKU-1", "SKU-2"]` returns listings that exactly match SKU-1 **OR** SKU-2.\n\n**Notes**:\n- SKU filter values are case-sensitive and must match an item\'s SKU exactly.\n- A single SKU may match multiple listings; SKUs are not required to be unique.\n- This filter returns all listings where the SKU exactly matches any value in the array.\n- The maximum number of returned listings is 200. If more than 200 listings are identified `BAD_INPUT_VALUE` is returned.\n\n**Maximum filter length:** 50 characters. If more than 50 characters are specified `BAD_INPUT_VALUE` is returned.'
    start_at_range: Optional["SellerListingDateTimeRangeInput"] = Field(
        alias="startAtRange", default=None
    )
    "Filter seller listings to return those listing that are scheduled to become active within a specified date/time range. This filter requires both `startAt` and `endAt` values be specified, and returns those seller listings that are scheduled to become active between the specified `startAt` date/time (inclusive) and `endAt` date/time (inclusive).\n- If a `startAt` value or `endAt` value is omitted `BAD_INPUT_VALUE` is returned.\n- If both `startAt` and `endAt` values are omitted, no date-range filtering is applied."


class SellerScheduledListingSearchInput(BaseModel):
    """Criteria to apply when searching for a seller's scheduled listings. It is strongly recommended that criteria be specified in order to limit the number of listings returned. If no criteria are specified, the search will require more time and the request may timeout."""

    filters: Optional["SellerScheduledListingSearchFilterInput"] = None
    "The filters to apply when searching for a seller's scheduled listings."
    pagination: Optional["PaginationInput"] = None
    "Pagination information to control the number of listings returned, the number of pages of data to return, and the starting point.\n- The maximum number of pages of data to be returned is 200.\n- The maximum number of listings that can be retrieved is 50,000.\n\nTo retrieve more than 50,000 records, apply additional filters to narrow the search or use date range filters to segment the queries.\n\n**Default Values**:\n- maxPageSize: 5\n- pageIndex: 0 (zero-indexed)\n\n**Constraints**:\n- maxPageSize <= 200\n- (maxPageSize * (pageIndex + 1)) <= 50,000\n\nExceeding the above limit returns a `BAD_INPUT_VALUE` error in the response."
    sort: Optional["SellerListingSortField"] = None
    "Sort field and sort order to be applied to the search results. If not specified, by default the results will be sorted in ascending order by their respective `START_TIME`."


class SendOrderInquiryMessageInput(BaseModel):
    """This input type is used for sending a message in a inquiry conversation. This type can be used to add communication between buyer and seller regarding a inquiry."""

    inquiry_id: str = Field(alias="inquiryId")
    "The unique identifier of the inquiry for which to send the message.\n\n**Note**: This must be a valid inquiry that the user has access to."
    message: str
    "The text content of the message to send.\n\n**Maximum length**: 500 characters"


class SendReturnMessageInput(BaseModel):
    """This input type defines the payload for the **sendReturnMessage** mutation provides fields for responding to an existing message in a conversation, which provides communication between buyer and seller regarding a return."""

    message: str
    "The reply text to include. The message is stored as provided and not localized.\n\n**Maximum length**: 500 characters"
    return_id: str = Field(alias="returnId")
    "The unique identifier of the return request for which to send a message. This must be a valid return ID that the user has permission to access."


class ShippingLogisticsOptionInput(BaseModel):
    """This type is used to add or modify one shipping logistics option that is provided by the seller."""

    cost: "AmountInput"
    "This object is used to specify the shipping cost to ship the order if the shipping service option specified in the corresponding **shippingServiceCode** field is used. To offer a shipping service option as free to the buyer, the value of this field is set to '0.0'.\n\n**Note**: The default currency of the eBay listing marketplace should be used."
    shipping_service_code: str = Field(alias="shippingServiceCode")
    "The enumeration value associated with the shipping service. In listing and Business Policy APIs, the enumeration values of shipping services are specified to set the shipping services that are available to ship the item.\n\n**Example**: UK_RoyalMailSecondClassStandard"


class StartListingPreviewsCreationInput(BaseModel):
    """This is the base type for the **startListingPreviewsCreation** mutation. It contains an array of **externalProducts** that need to be converted into eBay listing previews."""

    external_products: Optional[list["ExternalProductDetailsInput"]] = Field(
        alias="externalProducts", default=None
    )
    "This array is used to provide details of external products. Product details include title, images, product identifiers, product aspects, category name, and SKU value. In order to successfully identify an external product, send a title or an image, and include other fields such as product id (UPC, ISBN, or EAN). A SKU is optional, but it is highly recommended as it acts as a key to track/identify different external products."


class SubmitOrderInquiryReferralInput(BaseModel):
    """The input type for submitting a referral (review request) on an order inquiry. Select a reason from **OrderInquiryReferralAction.referralReasons** and provide its machine-readable **code** as **referralReasonCode** (see **PostPurchaseCaseReferralReason.code**). The provided **referralReasonCode** must match a valid **OrderInquiryReferralReason.code**."""

    inquiry_id: str = Field(alias="inquiryId")
    "The unique identifier of the inquiry for which the referral is being submitted. This must reference a valid inquiry that is eligible for referral."
    referral_reason_code: str = Field(alias="referralReasonCode")
    "The machine-readable reason code from a selected **OrderInquiryReferralReason** (see **PostPurchaseCaseReferralReason.code**)."


class SubmitReturnReferralInput(BaseModel):
    """This input type defines the payload for the **submitReturnReferral** mutation. This type provides the input for submitting a referral (review request) on an order return. Select a reason from `ReturnReferralAction.referralReasons` and provide its machine-readable `code` as `referralReasonCode` (see `PostPurchaseCaseReferralReason.code`)."""

    referral_reason_code: str = Field(alias="referralReasonCode")
    "The machine-readable reason code from a selected `OrderReturnReferralReason` (see **PostPurchaseCaseReferralReason.code**). For example, `REFER_RETURN_TO_EBAY`."
    return_id: str = Field(alias="returnId")
    "The unique identifier of the return for which the referral is being submitted. This required field must reference a valid, return eligible, return ID that the user has permission to access."


class UpdateInventoryInput(BaseModel):
    """This type is used to update the price and/or quantity for one to four items in fixed price listings. For each item identified in the array, either the price, the quantity, or both fields must be included. These items can all be separate SKUs in the same multiple-SKU listing, items in four different listings, or a combination of the two."""

    available_quantity: Optional[int] = Field(alias="availableQuantity", default=None)
    "The new available quantity for the item in the fixed-price listing. If the available quantity for the item is not changing, this field does not need to be included.\n\n**Note**: If you are not changing the available quantity, you can include this field with no value, but providing a null value will result in an execution error."
    fixed_price: Optional[str] = Field(alias="fixedPrice", default=None)
    "The new 'Buy it Now' price for the item in the fixed-price listing. If the price for the item is not changing, this field does not need to be included.\n\n**Notes**:\n- Up to two digits can be included to the right of the decimal point to indicate the new price, and the price will be in the currency of the listing marketplace.\n- If you are not changing the price, you can include this field with no value, but providing a null value will result in an execution error."
    listing_item_identifier: "ListingItemIdentifierInput" = Field(
        alias="listingItemIdentifier"
    )
    "This object is used to identify a specific item to update. An item within a single-SKU listing can be identified with a **listingId** or a **sku** value (if a sku value is defined in the listing). A **sku** value must be used for an item within a multiple-SKU listing.\n\n**Note**: Either the **listingId** or **sku** value is used to identify but don't use both."


class UpdateItemCommitmentTagInput(BaseModel):
    """This type is used to add or delete an item commitment tag for the corresponding item commitment."""

    action: TagUpdateAction
    "The enumeration value here controls whether the provided item commitment tags in the **tags** array are tags to add or delete. The supported values are:\n- `ADD`\n- `DELETE`"
    item_commitment: str = Field(alias="itemCommitment")
    "The unique identifier of the item commitment for which one or more tags will be added or deleted."
    tags: list[str]
    "This array is used to specify the tag to either add or delete for the corresponding item commitment.\n\n**Note**: One tag value per item commitment. Supported values are `acknowledged` and `unacknowledged`."


class UpdateListingAuctionPriceInput(BaseModel):
    """This type is used to add or modify the starting bid price and/or reserve price for an auction listing."""

    reserve_price: Optional[str] = Field(alias="reservePrice", default=None)
    "This field is used to add or modify the lowest price at which the seller is willing to sell an item in an auction listing. A small fee is charged to use this feature. If the **reservePrice** field value is not met or surpassed during bidding, the auction will end without a winning bidder. This price must be higher than the **startingBidPrice**. The price will be in the default currency for the marketplace for this listing. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format.\n\n**Notes**:\n- A Reserve Price can only be lowered in value and not increased, and if there are qualifying bids on the listing or the end time is less than 12 hours away, it can not be changed at all. See the [Setting a reserve price](https://www.ebay.com/help/selling/listings/selling-auctions/reserve-prices?id=4143) help topic for more information on how Reserve Prices work.\n- If there are no bids in the listing and the end time is more than 12 hours away, you can remove the Reserve Price be including this field and setting its value to `0.0`."
    starting_bid_price: Optional[str] = Field(alias="startingBidPrice", default=None)
    "This field is used to change the starting bid price for an auction listing. The first bid must meet or exceed this value or it will be rejected. The price will be in the default currency for the marketplace for this listing. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format.\n\n**Note**: The starting bid price cannot be changed once a listing has at least one qualifying bid."


class UpdateListingBestOfferTermsInput(BaseModel):
    """This type is used to make changes to **Best Offer** settings, including enabling or disabling the Best Offer feature, or to add, modify, or remove the auto-accept and auto-reject thresholds."""

    auto_accept_threshold: Optional[str] = Field(
        alias="autoAcceptThreshold", default=None
    )
    "Include this field to set, modify, or remove the auto-accept threshold price. Best Offers will be automatically accepted by the seller if they meet or exceed the price. For this field to have an effect, the listing category must support the Best Offer auto-accept feature and the corresponding **bestOfferEnabled** field must be included and set to `true`.\n\n**Note**: To remove the auto-accept threshold price if one is set up for the listing, included this field and use an empty or null value."
    auto_decline_threshold: Optional[str] = Field(
        alias="autoDeclineThreshold", default=None
    )
    "Include this field to set, modify, or remove the auto-decline threshold price. Best Offers will be automatically declined by the seller if the price is at or below this value. For this field to have an effect, the listing category must support the Best Offer auto-decline feature and the corresponding **bestOfferEnabled** field must be included and set to `true`.\n\n**Note**: To remove the auto-decline threshold price if one is set up for the listing, included this field and use an empty or null value."
    best_offer_enabled: Optional[bool] = Field(alias="bestOfferEnabled", default=None)
    "This boolean field is used to enable or disable the Best Offer feature for a fixed-price or auction listing. If set to `true`, the Best Offer feature is enabled, allowing potential buyers to make offers on the item. If set to `false` the Best Offer feature is disabled.\n\n**Notes**\n- For auction listings, the Buy It Now and Best Offer features cannot be used simultaneously.\n- If Best Offer is enabled for an auction listing, it is automatically disabled as soon as the listing receives a qualifying bid, and any pending offers or counteroffers are invalidated."


class UpdateListingBusinessEntityAddressInput(BaseModel):
    """This type is used to add or modify the street address for a business entity such as the product manufacturer or responsible person."""

    address_line_1: Optional[str] = Field(alias="addressLine1", default=None)
    "This field adds or modifies the first line of the entity's street address.\n\n**Maximum length**: 180 characters."
    address_line_2: Optional[str] = Field(alias="addressLine2", default=None)
    "This field adds or modifies the second line of the entity's street address. This field is not always used, but can be used for secondary address information such as 'Suite Number' or 'Apt Number'.\n\n**Maximum length**: 180 characters."
    city: Optional[str] = None
    "This field adds or modifies the city of the entity's street address.\n\n**Maximum length**: 64 characters."
    country: Optional[CountryAlpha2Code] = None
    "This field adds or modifies the two letter ISO 3166-1 standard abbreviation of the country of the entity's address."
    postal_code: Optional[str] = Field(alias="postalCode", default=None)
    "This field adds or modifies the postal code of the entity's street address."
    state_or_province: Optional[str] = Field(alias="stateOrProvince", default=None)
    "This field adds or modifies the state or province of the entity's street address.\n\n**Maximum length**: 64 characters"


class UpdateListingBusinessEntityContactInput(BaseModel):
    """This type is used to add or modify the phone number, email address, and/or the Contact/Support page URL for the product manufacturer or responsible person. At least one of the three fields in this type must be specified for a product manufacturer or responsible person."""

    contact_url: Optional[str] = Field(alias="contactUrl", default=None)
    "This field is used to specify the entity's URL for their online Contact Us/Support page.\n\n**Maximum length**: 250 characters"
    email: Optional[str] = None
    "This field is used to add or modify the entity's email address.\n\n**Maximum length**: 180 characters"
    phone: Optional[str] = None
    "This field is used to add or modify the entity's phone number.\n\n**Maximum length**: 64 characters"


class UpdateListingBuyerRestrictionsInput(BaseModel):
    """This type is used to disable or enable a seller's account-level buyer restrictions and/or set or modify a quantity limit per buyer threshold for a multiple-quantity, fixed price listing."""

    disable_buyer_restrictions: Optional[bool] = Field(
        alias="disableBuyerRestrictions", default=None
    )
    "This field can be included and set to `true` if the seller wishes to disable all buyer restrictions (that are set in the seller's account) for the listing, or set to `false` if the seller wishes to have all account-level buyer restrictions to apply to the listing."
    quantity_limit_per_buyer: Optional[int] = Field(
        alias="quantityLimitPerBuyer", default=None
    )
    "This field is used to set or modify the maximum quantity of items that a single buyer may purchase during the duration of a fixed price listing (single or multiple-variation). The buyer is blocked from the purchase if that buyer is attempting to purchase a quantity of items that will exceed this value. Previous purchases made by the buyer are taken into account. For example, if **quantityLimitPerBuyer** is set to `5` for a listing, and *Buyer1* purchases a quantity of three in a previous sale, *Buyer1* is only allowed to purchase an additional quantity of two in subsequent orders on the same listing."


class UpdateListingCharityInput(BaseModel):
    """This type is used if the seller wishes to make the listing a charitable listing, or if a charity is already set up, it is used to change the charitable organization and/or the donation percentage per sale."""

    charity_organization_id: Optional[str] = Field(
        alias="charityOrganizationId", default=None
    )
    "The unique identifier of the non-profit organization that will benefit from the sale of the item. The [Charity API](https://developer.ebay.com/api-docs/commerce/charity/resources/methods) can be used to retrieve the numeric identifiers for the charities and to find out more about the organization."
    donation_percentage: Optional[int] = Field(alias="donationPercentage", default=None)
    "This field sets the percentage of the purchase price that the seller chooses to donate to the selected non-profit organization for each sale generated by the listing. An integer value is used here with supported values ranging from 10 to 100. Within this range, only increments of 5 can be used, so 15, 20, 25, etc.\n\n**Minimum value**: 10\n**Maximum value**: 100"


class UpdateListingCountryPolicyInput(BaseModel):
    """This type is used to add or modify one or more country-specific product compliance or takeback policies. Up to 6 product compliance policies may be set per country, but only 1 takeback policy may be set per country."""

    country: CountryAlpha2Code
    "The two-letter ISO 3166-1 standard abbreviation for a country that hosts an eBay marketplace, a marketplace to which the corresponding policy or policies apply. The supported values are `GB`, `DE`, `FR`, `IT`, and `ES`."
    policy_ids: list[str] = Field(alias="policyIds")
    "This array is used to set or modify one or more country-specific product compliance policy ID values or one takeback policy ID value that will apply to the corresponding country. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used to retrieve all policies defined for a seller's account.\n\n**Note**: All country-specific product policies that the seller would like to apply to the corresponding country in the listing must be included in this array, and not just the new policies being added. There can only be one takeback policy per country, so there will only be just one takeback policy ID in this array."


class UpdateListingCustomPoliciesInput(BaseModel):
    """This type is used to add or modify global or country-specific product compliance and/or takeback policies for a listing."""

    product_compliance_policy_ids: Optional[list[str]] = Field(
        alias="productCompliancePolicyIds", default=None
    )
    "This array is used to add or modify the global product compliance policies (up to 6) that will be used for the listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all product compliance policies defined for a seller's account. The product compliance policies set with this array will apply to all countries where the seller operates. Product compliance policies provide buyers with important information and disclosures about products. Country-specific policies should be set with the **regionalProductCompliancePolicies** object instead.\n\n**Note**: All global product compliance policies that the seller would like to apply to the listing must be included in this array, and not just the new policies being added."
    regional_product_compliance_policies: Optional[
        "UpdateListingRegionalProductCompliancePoliciesInput"
    ] = Field(alias="regionalProductCompliancePolicies", default=None)
    "This object is used add or modify the country-specific product compliance policies that will be used for the listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all product compliance policies defined for a seller's account. Product compliance policies provide buyers with important information and disclosures about products. Country-specific policies may be needed where countries might have special legal/regulatory requirements. For example, if you sell batteries in a country requiring disclosures that apply only to that country, a country-specific product compliance policy could contain this information. If country-specific policies are not needed, use the **productCompliancePolicyIds** array instead.\n\n**Maximum number of product compliance policies allowed per marketplace**: 6 (with supported countries being GB, DE, FR, IT, and ES).\n**Maximum number of product compliance policies allowed per listing**: 30 (6 per country)."
    regional_takeback_policies: Optional[
        "UpdateListingRegionalTakebackPoliciesInput"
    ] = Field(alias="regionalTakebackPolicies", default=None)
    "This object is used to add or modify one or more country-specific takeback policies that will be used for a listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all takeback policies defined for a seller's account. The law in some countries may require sellers to take back a used product when the buyer buys a new product but wishes to dispose of it. Each country may only have one specific takeback policy. If a country-specific takeback policy is not needed, one global takeback policy is set with the **takebackPolicyId** field.\n\n**Maximum number of take back policies allowed per marketplace**: 1 (with supported countries being GB, DE, FR, IT, and ES).\n**Maximum number of take back policies allowed per listing**: 5 (1 per country)."
    takeback_policy_id: Optional[str] = Field(alias="takebackPolicyId", default=None)
    "This field is used to add, change, or remove the global takeback policy to use for the listing. The [getCustomPolicies](https://developer.ebay.com/api-docs/sell/account/resources/custom_policy/methods/getCustomPolicies) method can be used with the **policyTypes** query parameter to retrieve all takeback policies defined for a seller's account. The takeback policy set with this field will apply to all countries where the seller operates. Country-specific policies should be set with **regionalTakebackPolicies** object instead.\n\n**Note**: To remove a global takeback policy, include this field and set its value as empty or null."


class UpdateListingEnergyEfficiencyLabelInput(BaseModel):
    """This type is used to add or modify Energy Efficiency Label related information for such categories as appliances, smart phones, and tablets. Note that these three category types will also need Rating and Range product aspects. See the [Energy efficiency information](https://developer.ebay.com/api-docs/sell/static/inventory/energy-efficiency.html) topic for more information."""

    image_description: Optional[str] = Field(alias="imageDescription", default=None)
    "This field is used to add or modify a brief text-based summary of the information included on the Energy Efficiency Label for a product. The description should be concise and informative, providing key details about the energy efficiency of the product. If this field is provided, the **imageUrl** must also be provided.\n\n**Note**: If this field is included, the text in this field will overwrite the text in the current image description if it exists for the listing.\n\n**Maximum length**: 280 characters"
    image_url: Optional[str] = Field(alias="imageUrl", default=None)
    "This field is used to add or modify the URL to the Energy Efficiency Label image that is applicable to a product. This field is required if an Energy Efficiency Label is provided, and the URL provided must be an eBay Picture Services (EPS) URL using 'https'. The image resource of the **Media API** can be used to upload images to eBay.\n\n**Maximum length**: 200 characters"
    product_information_sheet_url: Optional[str] = Field(
        alias="productInformationSheetUrl", default=None
    )
    "The URL to the Product Information Sheet image that is applicable to a product. This field is required if an Energy Efficiency Label is provided, and the URL provided must be an eBay Picture Services (EPS) URL using 'https'. The image resource of the **Media API** can be used to upload images to eBay.\n\n**Maximum length**: 200 characters"


class UpdateListingExtendedProducerResponsibilityInput(BaseModel):
    """This type is used to add or modify an eco-participation fee for item(s) in a listing. An eco-participation fee is a mandatory charge designed to fund the recycling and proper disposal of certain products at the end of their lifecycle. Eco-participation fees are one part of the Extended Producer Responsibility regulation enforced in EU countries."""

    eco_participation_fee: str = Field(alias="ecoParticipationFee")
    "This is the fee paid for new items to the eco-organization (for example, *eco-organisme* in France). It is a contribution to the financing of the disposal of the item responsibly. In a multiple-SKU listing, this fee should be specified at the variation level and not in this field. The [getExtendedProducerResponsibilityPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getExtendedProducerResponsibilityPolicies) method can be used to see if a leaf category supports, requires, or recommends eco-participation fees at the listing or variation level."


class UpdateListingFulfillmentTermsInput(BaseModel):
    """This type is used to modify details on how the item will be delivered to the buyer. The data in this object includes available shipping services, ship-to and excluded shipping locations, shipping costs, package details, and more."""

    digital_delivery_supported: Optional[bool] = Field(
        alias="digitalDeliverySupported", default=None
    )
    "This field should be included if the seller wishes to enable or disable digital delivery of an item. A digital delivery item is an item that can be downloaded via a link or delivered to the buyer via email. The  [getListingTypePolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getListingTypePolicies) method can be used to see if a leaf category supports digital delivery."
    global_shipping_supported: Optional[bool] = Field(
        alias="globalShippingSupported", default=None
    )
    "This field is deprecated along with eBay's Global Shipping Program (GSP) and should not be used. The eBay International Shipping (eIS) program has replaced GSP as eBay's intermediated international shipping program. eIS is an account-level setting that is available to eligible sellers on the eBay US, UK, Germany, and Canada marketplaces. If the seller's account is opted into this feature, no boolean flag needs to be set in the listing or in the shipping business policy. eIS will automatically be a shipping option if that seller ships internationally."
    package_specifications: Optional[
        "UpdateListingShippingPackageSpecificationsInput"
    ] = Field(alias="packageSpecifications", default=None)
    "This object is used to add or modify information about the shipping package that will be used to ship the item, and includes package type, weight, and dimensions. Package weight is required when calculated shipping is used, and shipping services generally have dimension and weight restrictions."
    shipping_terms: Optional["UpdateListingShippingTermsInput"] = Field(
        alias="shippingTerms", default=None
    )
    "This object is used to modify information about where the item can be shipped, the shipping cost type, the shipping services offered, the handling time, applicable shipping discounts, and more."


class UpdateListingGlobalProductIdentifiersInput(BaseModel):
    """This type is used to provide a Global Trade Item Number (GTIN) for the item. GTIN is a globally unique identifier for trade items used by companies to identify products. GTINs include UPCs, EANs, and ISBNs. Optionally, eBay will search for a catalog product against a provided GTIN if the **includeEbayProductDetails** field is included and set to `true`. If a matching eBay catalog product is found, the listing will automatically be updated with product details of that catalog product, including product title, product description, product aspects, and stock photo(s)."""

    ean: Optional[str] = None
    "This field is used to supply a European Article Number (EAN) for a product. It is a 13-digit barcode standard used internationally for retail product identification. Also known as International Article Number. Some leaf categories may require an EAN, and you can use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see if a leaf category supports or requires this GTIN type. If you wish to search for an eBay catalog product based on this EAN, include the **includeEbayProductDetails** field and set its value to true."
    isbn: Optional[str] = None
    "This field is used to supply an International Standard Book Number (ISBN) for a product. It is a unique identifier for books and book-like products. Can be 10 digits (older format) or 13 digits (current format). Some leaf categories may require an ISBN, and you can use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see if a leaf category supports or requires this GTIN type. If you wish to search for an eBay catalog product based on this ISBN, include the **includeEbayProductDetails** field and set its value to true."
    upc: Optional[str] = None
    "This field is used to supply a Universal Product Code (UPC) for a product. It is a 12-digit barcode standard used primarily in North America for retail product identification. Some leaf categories may require a UPC, and you can use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see if a leaf category supports or requires this GTIN type. If you wish to search for an eBay catalog product based on this UPC, include the **includeEbayProductDetails** field and set its value to `true`."


class UpdateListingHazardousMaterialInput(BaseModel):
    """This type is used to add or modify hazardous material related information about a product, including pictograms and statements. The [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method can be used to see which leaf categories require or recommend hazardous material information."""

    additional_information: Optional[str] = Field(
        alias="additionalInformation", default=None
    )
    "This field is used by the seller to add or modify component information for the listing. For example, component information can provide the specific material of Hazmat concern.\n\n**Note**: If this field is included, the text in this field will overwrite the current additional info text if it exists for the listing.\n\n**Maximum length**: 120 characters."
    pictogram_codes: Optional[list[str]] = Field(alias="pictogramCodes", default=None)
    "This array is used to add or modify one to four pictogram codes that represent the possible hazard(s) that a product poses. The pictograms that are stated on the product's Safety Data Sheet should be used. Use the [getHazardousMaterialsLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getHazardousMaterialsLabels) method to retrieve the codes that can be passed into this array. The pictogram(s) that the code(s) represent will be painted on the created listing.\n\n**Note**: All pictogram codes that the seller wishes to associate with the listing should be included in this array, and not just the new ones that are being added."
    signal_word_code: Optional[str] = Field(alias="signalWordCode", default=None)
    "This field is used to add or modify the hazardous material signal word for the product. Use the [getHazardousMaterialsLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getHazardousMaterialsLabels) method to retrieve the strings that can be passed into this array."
    statement_codes: Optional[list[str]] = Field(alias="statementCodes", default=None)
    "This array is used to add or modify one to eight hazardous statement codes that are applicable to the product. These codes map to actual hazardous statement text. Use the [getHazardousMaterialsLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getHazardousMaterialsLabels) method to retrieve the statement codes that can be passed into this array. The hazardous statements that the code(s) represent will be painted on the created listing.\n\n**Note**: All statement codes that the seller wishes to associate with the listing should be included in this array, and not just the new ones that are being added."


class UpdateListingInput(BaseModel):
    """The base request type for the **updateListing** mutation. This type is used to add or modify listing details for an active or scheduled eBay listing. The details that can be modified include listing terms and price and quantity information for each item available for sale in the listing. For multiple-SKU listings, the **listingVariations** object will be used to add or modify variation information for a multiple-SKU listing."""

    listing_identifier: "ListingIdentifierInput" = Field(alias="listingIdentifier")
    "This object is used to identify the listing to be updated. The listing can either be identified with the **listingId** or the SKU value if defined in the listing."
    listing_items: Optional["UpdateListingItemsInput"] = Field(
        alias="listingItems", default=None
    )
    "Use this array in an **updateListing** mutation if you need to update one or more purchasable items. A single-SKU listing will only have one item object, while a multiple-SKU listing will have numerous item objects. Each item object will have price, quantity, and global product identifiers if applicable. Item objects within multiple-SKU listings will show unique traits that differentiate them from the rest of the variations within the listing."
    listing_terms: Optional["UpdateListingTermsInput"] = Field(
        alias="listingTerms", default=None
    )
    "This object is used to add or modify any listing terms details for the active or scheduled listing, including payment terms, return policy, fulfillment terms, and more."
    listing_variations: Optional["UpdateListingVariationsInput"] = Field(
        alias="listingVariations", default=None
    )
    "This object is used to add or modify variation details for an active or scheduled multiple-SKU listing. This object includes details on the available product variations within the listing, and which traits are different for each of these variations. Products in a multiple-SKU listing tend to vary by one or more traits such as color and size, and interested buyers need to select which variation they want to purchase. For example, the `Blue, Large` t-shirt."
    marketplace: ListingMarketplace
    "This field is used to identify the eBay marketplace where the listing exists. Generally, a listing will remain on the same eBay marketplace. See [`ListingMarketplace`] for list of supported enumeration values. It determines the regional settings, currency, and other marketplace-specific configurations."
    options: Optional["ListingOptionsInput"] = None
    "This object allows a user to run a **updateListing** mutation in validation mode, which means that the listing object will be validated, but a successful mutation will not update a listing."
    product: Optional["UpdateListingProductInput"] = None
    "This object is used to add or modify product data for an active or scheduled listing. Product data under this object includes title, description, product aspects, item condition, images, and more."


class UpdateListingItemAvailabilityInput(BaseModel):
    """This type is used to update the available quantity for a purchasable item."""

    quantity_available: int = Field(alias="quantityAvailable")
    "This field updates the quantity available for an item. For auction listings, this value must always be 1. For a multiple-SKU listing, each item variation can have its own quantity value, allowing sellers to manage inventory for each variation independently.\n\n**Note**: For a multiple-SKU listing, the quantity for an item variation can be set to 0 if the SKU is temporarily out of stock, but a seller wishes to retain the variation and restock inventory for that SKU at a later time."


class UpdateListingItemCompatibilitiesInput(BaseModel):
    """This type is used to add or modify the list of motor vehicles or assemblies that are compatible with a Parts & Accessories item. This structured compatibility information helps buyers filter and find parts that are compatible with their specific vehicles."""

    item_compatibilities: Optional[list["UpdateListingItemCompatibilityInput"]] = Field(
        alias="itemCompatibilities", default=None
    )
    "This array is used to add or update the list of compatible vehicles or assemblies through a set of name-value pairs such as *Year*, *Make*, and *Model*. The required/applicable names and values are specific to the primary category for the listing, and can be found using the [getCompatibilityPropertyNames](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyNames) and [getCompatibilityPropertyValues](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyValues) methods of the **Metadata API**.\n\n**Max compatibilities allowed on a listing**: 3000"
    replace_all: Optional[bool] = Field(alias="replaceAll", default=None)
    "This field indicates if the entire compatibility list is to be deleted. If `true`, all existing compatibilities will be removed from the listing's compatibility list. If `false` or omitted, the compatibilities specified in the `itemCompatibilities` will be added or updated in the listing's compatibility list.\n\n**Default value**: false"


class UpdateListingItemCompatibilityInput(BaseModel):
    """This type is used to add or modify the list of motor vehicles or assemblies that are compatible with a Parts & Accessories item. This structured compatibility information helps buyers filter and find parts that are compatible with their specific vehicles."""

    compatibilities: list["NameValuesPairInput"]
    "This array is used to add or modify the list of compatible vehicles or assemblies that are compatible with a Parts and Accessory item. The required/applicable names and values are specific to the primary category for the listing, and can be found using the [getCompatibilityPropertyNames](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyNames) and [getCompatibilityPropertyValues](https://developer.ebay.com/api-docs/sell/metadata/resources/compatibilities/methods/getCompatibilityPropertyValues) methods of the **Metadata API**.\n\n**Note**: If any changes are being made to the compatibility list, the full set of compatibility property name-value pairs that you wish to be on the listing must be included, and not just the compatibility list data that is being added or modified.\n\n**Max number of allowed fitments on the listing**: 3000.\n**Max compatibility name length**: 65\n**Max compatibility value length**: 65"
    compatibility_notes: Optional[str] = Field(alias="compatibilityNotes", default=None)
    "The seller can use this field to add or modify compatibility notes pertaining to the parts compatibility being specified. For example, if this compatibility information applies to a vehicle, a seller may use this field to specify the placement of the part on a vehicle or the type of vehicle a part fits.\n\n**Note**: If this field is used, the text provided in the field will completely overwrite the current compatibility notes text if it exists for the listing.\n\n**Maximum length**: 500 characters."
    remove_compatibility_from_listing: Optional[bool] = Field(
        alias="removeCompatibilityFromListing", default=None
    )
    "This field indicates if the compatibility is to be deleted. If `true`, the compatibility specified by the `compatibilities` will be removed from the listing's compatibility list. If `false` or omitted, the compatibility specified by the `compatibilities` will be added or updated in the listing's compatibility list.\n\n**Default value**: false"


class UpdateListingItemConditionDescriptorInput(BaseModel):
    """This type is used to add or modify condition descriptor data (through name-value pairs) for a single graded and ungraded trading card listing in one of the following categories: *Non-Sport Trading Card Singles (183050)*, *CCG Individual Cards (183454)*, and *Sports Trading Card Singles (261328)*. Graded cards require the **Grader** and the **Grade** descriptors, while ungraded cards require a **Card Condition** descriptor unique to trading cards, such as 'Near mint or better'."""

    additional_information: Optional[str] = Field(
        alias="additionalInformation", default=None
    )
    "This field can be used to add or modify additional information about a condition descriptor. One example is using this field to specify the **Certification Number** for a graded card.\n\n**Note**: If this field is used, the text provided in the field will completely overwrite the current additional information text if it exists for the listing.\n\n**Maximum length**: 30 characters"
    name: Optional[str] = None
    "This field is used to add or change the alphanumeric identifier of the condition descriptor that maps to the condition descriptor name. The IDs for condition descriptor names can be found by using the [getItemConditionPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getItemConditionPolicies) method of the **Metadata API**, passing in the category ID as a filter query parameter. Condition descriptor names for graded cards include **Grader** and **Grade** (both required) and **Certification Number** (optional), and condition descriptor names for ungraded cards include **Card Condition**."
    values: Optional[list[str]] = None
    "This array is used to add or change the alphanumeric identifier of the condition descriptor value that maps to an actual value supported by the condition descriptor. For example, graded cards require **Grader** and **Grade** as condition descriptor names, so the value(s) in this array will show the organization that graded the card and the card's actual grade, which ranges from 1 to 10. The numeric IDs for condition descriptor values can be found by using the [getItemConditionPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getItemConditionPolicies) method of the **Metadata API**, passing in the category ID as a filter query parameter. Locate the Condition descriptor name first in the response, and then look for the corresponding values in the **conditionDescriptorValues** array of that response."


class UpdateListingItemConditionInput(BaseModel):
    """This type is used to change the condition of the item, to add or modify the condition description for a used item, or to make any changes to the condition descriptor data for a single trading cards listing."""

    condition_description: Optional[str] = Field(
        alias="conditionDescription", default=None
    )
    "This field is used to add or modify additional details about a non-new item's physical state, including any defects, wear, or other characteristics that affect its condition. This field can be used for all categories except those that require the **conditionDescriptors** array.\n\n**Note**: If this field is used, the text provided in the field will completely overwrite the current condition description if one exists for the listing.\n\n**Maximum length**: 1000 characters."
    condition_descriptors: Optional[
        list["UpdateListingItemConditionDescriptorInput"]
    ] = Field(alias="conditionDescriptors", default=None)
    "This array is used to add or modify item condition information (through name-value pairs) for a single graded and ungraded trading card listed in the following categories: *Non-Sport Trading Card Singles (183050)*, *CCG Individual Cards (183454)*, and *Sports Trading Card Singles (261328)*. Graded cards require the **Grader** and the **Grade** descriptors, while ungraded cards require a **Card Condition** descriptor unique to trading cards, such as 'Near mint or better'.\n\n**Note**: If any changes are being made to condition descriptor data, the full set of condition descriptor name-value pairs that you wish to be on the listing must be included, and not just the condition descriptor data that is being added or modified."
    condition_id: Optional[str] = Field(alias="conditionId", default=None)
    "This field is used to change the item's condition using the numeric identifier for a condition. Supported conditions and the text used to describe the conditions vary by marketplace and leaf category. Use the [getItemConditionPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getItemConditionPolicies) method to get the supported condition IDs and their descriptions for leaf categories."


class UpdateListingItemInput(BaseModel):
    """This type is used to modify a specific purchasable item within a listing, allowing you to create, update, or remove them. It includes a unique combination of identifying characteristics such as global identifiers, listing terms, availability, price, and regulatory information requirements. Every listing contains at least one item, providing a unified approach that works transparently across simple single-SKU listings and complex multiple-SKU listing."""

    item_terms: Optional["UpdateListingItemTermsInput"] = Field(
        alias="itemTerms", default=None
    )
    "This object is used to modify the pricing information or available quantity, and can also be used to add or modify the eco-participation fee (if applicable) for a purchasable item."
    product: Optional["UpdateListingItemProductInput"] = None
    "For either a single-SKU or a multiple-SKU listing, this object can be used to add or modify a Global Trade Item Number (GTIN) for a product or an eBay product ID (ePID). If the ePID is found or if a provided GTIN value is matched to an eBay catalog product, the product details of that product definition will overwrite conflicting product details for the active or scheduled listing. For a multiple-SKU listing, the **traits** array will be required if the seller is adding a new variation to the listing. The **traits** array identifies the unique traits of a variation within that multiple-SKU listing. Common unique traits within a multiple-SKU listing are `Color` and `Size`. For example, a `Blue, Large` shirt. Each item in a multiple-SKU listing must have a unique combination of trait values."
    remove_item_from_listing: Optional[bool] = Field(
        alias="removeItemFromListing", default=None
    )
    "The field indicates whether to delete this variation. If set to true, the variation is removed from the listing. Note that this is only applicable for multiple-SKU listings; for single-SKU listings, the field value is ignored if included.\n\n**Default value**: false"
    sku: Optional[str] = None
    "The seller-defined Stock-Keeping Unit (SKU) that uniquely identifies a purchasable item in the listing. When updating a SKU-managed listing, the behavior of this field is conditional. For single-SKU listings, this field is ignored, as the listing is already identified by its SKU. For multiple-SKU listings, you must provide a variation's existing SKU to identify it for modification (e.g. changing its price). To add a new variation, you must assign it a new SKU, and this value must be unique for each variation in the listing.\n\n**Important**: For update operations, the presence of a SKU in the item object will cause the listing to be treated as a multiple-SKU (MSKU) listing.\n\n**Maximum length**: 50 characters"


class UpdateListingItemLocationInput(BaseModel):
    """This type is used to update the item's physical location. Item location is required for every listing. The **country** field is always required, and either the **postalCode** or **location** must also be provided, but not necessarily both."""

    country: Optional[CountryAlpha2Code] = None
    "The two-letter country code, as defined in the ISO-3166 standard, must be specified in this field to indicate the country where the item is located. Please keep in mind that the item is often located in the same country as the listing marketplace, but this is not a requirement."
    location: Optional[str] = None
    "The field indicates the geographic location (city and state/province) where the listing is physically located. If you do not provide a value in this field, you must provide a value in the **postalCode** field and the field value will be derived from the postal code.\n\nFor the `CLASSIFIED_AD` format for Motor vehicles, the value provided in the field is used as item location only if the **addressLine1** and **addressLine2** fields of the **UpdateListingSellerContactInput** are not provided. If the **addressLine1** and **addressLine2** fields of the **UpdateListingSellerContactInput** are provided, the item location field value is ignored.\n\n**Maximum length**: 200 characters"
    postal_code: Optional[str] = Field(alias="postalCode", default=None)
    "The postal code (zip code) where the listing is physically located. Either the **location** field or the **postalCode** field must be specified or an error will occur. Postal/zip code format varies by region. e.g. US: 5-digit numeric codes (e.g., 12345), Australia: 4-digit numeric codes (e.g., 2000), GB: Variable-length alphanumeric codes with letters and numbers (e.g., SW1A 1AA). Other regions follow local postal service standards."


class UpdateListingItemPricingTermsInput(BaseModel):
    """This type is used to update price data for an item in a listing, including the price for a fixed price listing or the 'Buy it Now' price for an auction listing. Other price fields include auction reserve price, and other settings related to discount pricing features."""

    auction_price: Optional["UpdateListingAuctionPriceInput"] = Field(
        alias="auctionPrice", default=None
    )
    "This object is used to add or modify the starting bid price and/or reserve price for an auction listing."
    fixed_price: Optional[str] = Field(alias="fixedPrice", default=None)
    "This field updates the price of a fixed price item or the 'Buy it Now' price for an auction listing. The 'Buy it Now' option is disabled for an auction listing as soon as that listing has a qualifying bid. The price will be in the default currency for the marketplace for this listing. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format.\n\n**Note**: For update operations, the mapping behavior depends on the presence of auction price object. If only `fixedPrice` is provided (no `auctionPrice` object), it will be treated as a fixed price listing. If `fixedPrice` is provided along with `auctionPrice` object, it will be treated as an auction listing."
    marketing_price: Optional["UpdateListingMarketingPriceInput"] = Field(
        alias="marketingPrice", default=None
    )
    "This object is used to add or modify pricing and other settings related to the Minimum Advertised Price, Strikethrough Pricing, or eBay Outlet features. All three of these features are restricted and sellers must qualify to use them."


class UpdateListingItemProductInput(BaseModel):
    """This type can be used to add or modify a Global Trade Item Number (GTIN) for a product or add an eBay product ID (ePID). If the ePID is found or if a provided GTIN value is matched to an eBay catalog product, the product details of that product definition will overwrite conflicting product details of the active or scheduled listing. For a multiple-SKU listing, the **traits** array would be needed if the seller wants to add a new variation to an active or scheduled multiple-SKU listing. The **traits** array identifies the unique traits of the variation within that multiple-SKU listing. Common unique traits within a multiple-SKU listing are 'Color' and 'Size'. For example, a 'Blue, Large' shirt. Each item in a multiple-SKU listing must have a unique combination of trait values."""

    product_identifiers: Optional["UpdateListingProductIdentifiersInput"] = Field(
        alias="productIdentifiers", default=None
    )
    "This object is used to add or modify a Global Trade Item Number (GTIN) or add an eBay product ID (ePID) for a product. If an eBay catalog product is found that maps to a GTIN or an ePID, product details of that eBay catalog product will be used to update the product details of the active or scheduled listing. The product details in a catalog product include product title, product description, aspects, eBay leaf category, and stock photo.\n\n**Note**: If an eBay catalog product is found and used to update a listing, any other product-related details defined in the listing may be dropped."
    traits: Optional[list["NameValuePairInput"]] = None
    "This array is needed if the seller wants to add a new variation to an active or scheduled multiple-SKU listing. This array is used to provide the traits that make each item unique in context of the multiple-SKU listing. Each item in a multiple-SKU listing must have a unique combination of trait values, and the trait names and trait values specified here must be defined as available trait names and trait values in the **variationDetails** object. An error will be thrown if the specified traits do not match the variation traits defined in the **variationDetails** object.\n\n**Notes**:\n- The trait names and values must match the marketplace's language and locale.\n- The maximum allowed traits is 5"


class UpdateListingItemsInput(BaseModel):
    """This type is used to make updates to an array of one or more purchasable items. A single-SKU listing will only have one item object, while a multiple-SKU listing will have numerous item objects. Each item object will have price, quantity, and global product identifiers if applicable. Item objects within multiple-SKU listings will show unique traits that differentiate them from the rest of the variations within the listing."""

    items: list["UpdateListingItemInput"]
    'This array is used to manage the list of items or variations in the listing, allowing you to create, update, or remove them. For a single-SKU listing, this array must contain exactly one item. For a multiple-SKU listing, it must contain one item for each product variation (e.g. one for "Red / Large", one for "Blue / Small").\n\n**Maximum number of items for a multiple-SKU listing**: 250.'


class UpdateListingItemTermsInput(BaseModel):
    """This type is used to update quantity and pricing information for a purchasable item, or is also used to provide or update an eco-participation fee if applicable for the item."""

    availability: Optional["UpdateListingItemAvailabilityInput"] = None
    "This object is used to update the available quantity for a purchasable item. Quantity is required for all purchasable items."
    extended_producer_responsibility: Optional[
        "UpdateListingExtendedProducerResponsibilityInput"
    ] = Field(alias="extendedProducerResponsibility", default=None)
    "This object is used to add or modify an eco-participation fee for an item. An eco-participation fee is a mandatory charge designed to fund the recycling and proper disposal of certain products at the end of their lifecycle. Eco-participation fees are one part of the Extended Producer Responsibility regulation enforced in EU countries."
    pricing_terms: Optional["UpdateListingItemPricingTermsInput"] = Field(
        alias="pricingTerms", default=None
    )
    "This object is used to update price data for a purchasable item, including the price for a fixed price item or the *Buy it Now* price for an auction item. Other price fields include auction reserve price, and other settings related to discount pricing features."


class UpdateListingLifecycleTermsInput(BaseModel):
    """This type is used to change the duration of the listing, and can also be used to modify the future date when a scheduled listing will become active."""

    listing_duration_in_days: Optional[ListingDurationInDays] = Field(
        alias="listingDurationInDays", default=None
    )
    "This field is used to change the duration of an active or scheduled listing. All fixed price listings must be set to `GTC`(Good 'til Cancelled), but the listing duration days of auction and ad listings may vary based on marketplace and category. The [getListingTypePolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getListingTypePolicies) method can be used to see supported durations for each leaf category.\n\n**Note**: A change to the duration of an active auction listing must be made within two hours of the listing going live, and once an auction has one or more qualifying bids, the duration can't be changed."
    scheduled_to_start_at: Optional[str] = Field(
        alias="scheduledToStartAt", default=None
    )
    "This field is used if the user wishes to modify the publish date date of a scheduled listing that has not yet gone active. This field cannot be used for an active listing. The timestamp specified in this field must be a future date. For more information on eBay scheduled listings, see the [Listing durations and timings](https://www.ebay.com/help/selling/listings/creating-managing-listings/selecting-listing-duration?id=4652) help topic."


class UpdateListingLocalDistanceInput(BaseModel):
    """This type is used to add or modify the radius for a local listing, making it available to buyers within that specified area. The seller's supplied **postalCode** or **location** field value will be used as the center point for this radius."""

    distance: int
    "The numeric value for the radius. The unit of measurement for this value is specified in the **distanceUnit** field. This value defines the radius of the area around the seller's location where the listing will be visible to local buyers. The user can call the [getMotorsListingPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getMotorsListingPolicies) method of the **Metadata API** to get supported distances. Look for the [localListingDistances](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getMotorsListingPolicies#response.motorsListingPolicies.localListingDistances) array in the response."
    distance_unit: Optional[DistanceUnit] = Field(alias="distanceUnit", default=None)
    "The unit of measurement used for the **distance**. Currently, the only supported value is `MILES`."


class UpdateListingManufacturerInput(BaseModel):
    """This type is used to add a product manufacturer contact or to update any of the data currently associated with the product manufacturer that is already defined in the listing. As a part of General Product Safety Regulation (GPSR) requirements, sellers operating in, or shipping to EU-based countries or Northern Ireland are conditionally required to provide product manufacturer information in their eBay listings."""

    address: Optional["UpdateListingBusinessEntityAddressInput"] = None
    "This object adds or modifies the street address for the product manufacturer."
    company_name: Optional[str] = Field(alias="companyName", default=None)
    "This field adds or modifies the name of the company that manufactured the product. This field is required if manufacturer information is supplied.\n\n**Maximum length**: 100 characters."
    contact: Optional["UpdateListingBusinessEntityContactInput"] = None
    "This object is used to add or modify the phone number, email address, and/or the Contact/Support page URL for the product manufacturer. At least one of the three is required if manufacturer information is supplied."


class UpdateListingMarketingPriceInput(BaseModel):
    """This type adds or modifies pricing and other settings related to the Minimum Advertised Price, Strikethrough Pricing, or eBay Outlet features. All three of these features are restricted and sellers must qualify to use them."""

    made_for_outlet_comparison_price: Optional[str] = Field(
        alias="madeForOutletComparisonPrice", default=None
    )
    "This field is used to set/modify and display the **Made for Outlet** comparison price for a listing, and can only be used if the listing will be displayed on an eBay Outlet page. This is a restricted feature that sellers must qualify to use. The price format must be according to the marketplace's currency format. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."
    minimum_advertised_price: Optional[str] = Field(
        alias="minimumAdvertisedPrice", default=None
    )
    "This field is used to set/modify the Minimum Advertised Price (MAP) for a listing. MAP is an agreement between suppliers (or manufacturers (OEM)) and the retailers (sellers) stipulating the lowest price a listing is allowed to be advertised at. Sellers can offer prices below MAP by means of other discounts. This only applies to fixed price listings and auction listings with the 'Buy It Now' option. This is a restricted feature that sellers must qualify to use. The price format must be according to the marketplace's currency format. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."
    minimum_advertised_price_exposure: Optional[
        ListingMinimumAdvertisedPriceExposure
    ] = Field(alias="minimumAdvertisedPriceExposure", default=None)
    "This field is only applicable for the Minimum Advertised Price feature, and controls whether the discounted price is shown to buyers prior to checkout by the buyer clicking on a link on the View Item page, or the discounted price is shown just prior to checkout when the buyer has clicked the Buy button. See [`ListingMinimumAdvertisedPriceExposure`] for the list of supported enumeration values."
    original_retail_price: Optional[str] = Field(
        alias="originalRetailPrice", default=None
    )
    "This field sets the 'originalRetailPrice' for a listing. This price must be provided if a qualified seller is using the Strikethrough Price feature. The 'originalRetailPrice' price is the actual retail price set by the manufacturer (OEM). The price specified in this field should always be more than the price specified in the **fixedPrice** field. The price format must be according to the marketplace's currency format. See the [Get Currencies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCurrencies) call for more information on the currency format."
    sold_off_ebay: Optional[bool] = Field(alias="soldOffEbay", default=None)
    "This field is used to change the boolean value of the **soldOffEbay** field, whose default value is 'false' when creating a listing. This field is only applicable for the Strikethrough Price feature, and is used to indicate whether or not the same item was being sold on another e-commerce site at the manufacturer suggested (OEM) retail price. If the Strikethrough Price feature is being used, either this field or the **soldOnEbay** field must be included and set to 'true', and it is acceptable for them both to be included and set to 'true'. Set this field to 'true' if the item was being sold on another e-commerce site at the manufacturer suggested (OEM) retail price."
    sold_on_ebay: Optional[bool] = Field(alias="soldOnEbay", default=None)
    "This field is used to change the boolean value of the **soldOnEbay** field, whose default value is 'false' when creating a listing. This field is only applicable for the Strikethrough Price feature, and is used to indicate whether or not the same item was being sold on an eBay marketplace at the manufacturer suggested (OEM) retail price. If the Strikethrough Price feature is being used, either this field or the **soldOffEbay** field must be included and set to 'true', and it is acceptable for them both to be included and set to 'true'. Set this field to 'true' if the item was being sold on an eBay marketplace at the manufacturer suggested (OEM) retail price."


class UpdateListingMotorVehicleDepositInput(BaseModel):
    """This type is used when the seller requires a deposit to secure the purchase of a motor vehicle. The settings under this object include the amount of the deposit, when the deposit is due, and when the full payment of the motor vehicle is due."""

    days_to_make_full_payment: Optional[ListingTimeDuration] = Field(
        alias="daysToMakeFullPayment", default=None
    )
    "This field is used to set or modify the due date (in days) for the buyer to pay off the full balance of the motor vehicle. The clock starts on the full payment due date as soon as the buyer commits to buying the vehicle by clicking the 'Buy It Now' button, by winning the auction, or by the seller accepting that buyer's Best Offer/counteroffer. The supported values here are `DAYS_3` `DAYS_7`, `DAYS_10`, and `DAYS_14`."
    deposit_amount: Optional[str] = Field(alias="depositAmount", default=None)
    "This field sets or modifies the deposit amount to secure the purchase of a motor vehicle. This field is required if the seller is requiring a deposit. This deposit must be made immediately by the buyer if **immediatePay** is set to 'true', or within 24, 48, or 72 hours (set with **hoursToDeposit** field) if **immediatePay** is set to 'false'.\n\n**Maximum value**: 2000 USD (non-immediate pay), 500 USD (immediate pay)"
    deposit_required: Optional[bool] = Field(alias="depositRequired", default=None)
    "This boolean field is included and set to 'true' if the seller requires a deposit to secure the purchase of a motor vehicle.\n\n**Note**: If a motor vehicle deposit is currently required for the motor vehicle listing, but the seller wants to disable, the field can be included and set to 'false'."
    hours_to_deposit: Optional[int] = Field(alias="hoursToDeposit", default=None)
    "This field is used to set the deadline (in hours) for the motor vehicle deposit. The deposit amount is specified in the **depositAmount** field. The clock starts on the deposit deadline as soon as the buyer commits to buying the vehicle by clicking the 'Buy It Now' button, by winning the auction, or by the seller accepting that buyer's Best Offer/counteroffer. The three supported integer values here are 24, 48, and 72 (hours). If **immediatePay** is 'true', and the listing qualifies for immediate payment (e.g. the 'Buy It Now' button is used), this field will not be applicable, since the buyer will be required to pay any deposit amount immediately (and not within 24, 48, and 72 hours)."


class UpdateListingMotorVehicleIdentifierInput(BaseModel):
    """This type is needed for motor vehicle listings to provide the Vehicle Identification Number (VIN) or the Vehicle Registration Mark (VRM) for the motor vehicle."""

    vin: Optional[str] = None
    "This field is used to add or change the Vehicle Identifier Number (VIN) of the motor vehicle that is to be sold. The VIN or the VRM IDs are needed for motor vehicle listings."
    vrm: Optional[str] = None
    "This field is used to add or change the Vehicle Registration Mark (VRM) of the motor vehicle that is to be sold. The VIN or the VRM IDs are needed for motor vehicle listings."


class UpdateListingOverrideShippingOptionInput(BaseModel):
    """This type is used to override the shipping costs for one or more domestic or international shipping service options defined in the fulfillment business policy being used for the listing. The shipping costs provided will only affect the listing and will not update the fulfillment business policy."""

    additional_unit_shipping_cost: Optional[str] = Field(
        alias="additionalUnitShippingCost", default=None
    )
    "This field is used to override the additional unit shipping cost set in the fulfillment business policy for the shipping service option identified through the corresponding **rank** field. The dollar value supplied here will be used when calculating the total shipping cost when a buyer is purchasing multiple quantities of the same line item. Note that this value should never be higher than the base shipping cost.\n\n**Note**: If the additional shipping cost of the corresponding shipping service was already overriding the cost set up in the fulfillment business policy, the dollar value supplied here will replace that value."
    international_shipping_option: Optional[bool] = Field(
        alias="internationalShippingOption", default=False
    )
    "This field is used to specify if the shipping service option identified through the corresponding **rank** field is a shipping service. The value of this field should be set to 'false' if the shipping service is a domestic shipping service, and 'true' if it is an international shipping service.\n\n**Default value**: false"
    rank: int
    "The integer value specified here identifies the shipping service in the fulfillment business policy whose cost value(s) will be overridden. This should be a positive integer from 1 to 4 if overriding a shipping service option that ships within the marketplace or from 5 to 9 if overriding an shipping service option that ships outside of the marketplace. A rank value of '1' means it is the first shipping option displayed in the View Item page."
    shipping_cost: Optional[str] = Field(alias="shippingCost", default=None)
    "This field is used to override the shipping cost set in the fulfillment business policy for the shipping service option identified through the corresponding **rank** field. The dollar value supplied here will be used when calculating the total shipping cost for the line item.\n\n**Note**: If the shipping cost of the corresponding shipping service was already overriding the cost set up in the fulfillment business policy, the dollar value supplied here will replace that value."


class UpdateListingPackageDimensionsInput(BaseModel):
    """This type is used to add or modify the dimensions of the shipping package according to the unit of measurement applicable to the marketplace. When specifying the dimensions of the shipping package, all three values (length, width, and height) are required. The precision of the dimension values is up to two decimal places."""

    height: Optional[float] = None
    "The height (or depth) of the shipping package according to the unit of measurement applicable to the marketplace. For English measurement system, the supported unit of measurement is inches. For Metric measurement system, the supported unit of measurement is centimeters. The precision of the dimension values is up to two decimal places.\n\n**Minimum value**: 0.1\n**Maximum value**: As allowed by the selected shipping service"
    length: Optional[float] = None
    "The length of the shipping package according to the unit of measurement applicable to the marketplace. For English measurement system, the supported unit of measurement is inches. For Metric measurement system, the supported unit of measurement is centimeters. The precision of the dimension values is up to two decimal places.\n\n**Minimum value**: 0.1\n**Maximum value**: As allowed by the selected shipping service"
    width: Optional[float] = None
    "The width of the shipping package according to the unit of measurement applicable to the marketplace. For English measurement system, the supported unit of measurement is inches. For Metric measurement system, the supported unit of measurement is centimeters. The precision of the dimension values is up to two decimal places.\n\n**Minimum value**: 0.1\n**Maximum value**: As allowed by the selected shipping service"


class UpdateListingPackageWeightInput(BaseModel):
    """This type is used to add or modify the weight of the shipping package according to the unit of measurement applicable to the marketplace. The weight of the shipping package is required when the listing is using the calculated shipping cost type. For English measurement system, the supported unit of measurement is pounds for **majorUnit** and ounces for **minorUnit**. For Metric measurement system, the supported unit of measurement is kilograms for **majorUnit** and grams for **minorUnit**."""

    major_unit: Optional[int] = Field(alias="majorUnit", default=None)
    "The major weight value of the shipping package according to the unit of measurement applicable to the marketplace. The major weight value is the whole number part of the weight. For English measurement system, the supported unit of measurement for **majorUnit** is pounds. For Metric measurement system, the supported unit of measurement for **majorUnit** is kilograms.\n\n**Note**: If the package weighs less than one pound or one kilogram, *0* can be used as the value for this field.\n\n**Minimum value**: 0\n**Maximum value**: As allowed by the selected shipping service"
    minor_unit: Optional[int] = Field(alias="minorUnit", default=None)
    "The minor weight value of the shipping package according to the unit of measurement applicable to the marketplace. The minor weight value is the decimal part of the weight. For English measurement system, the supported unit of measurement for **minorUnit** is ounces. For Metric measurement system, the supported unit of measurement for **minorUnit** is grams.\n\n**Minimum value**: 0\n**Maximum value**: 15 for English measurement system (ounces); 999 for Metric measurement system (grams)."


class UpdateListingPaymentTermsInput(BaseModel):
    """This type is used to modify various payment terms and information for the listing, including offline payment methods and motor vehicle deposit information. This object also has a **businessPolicyId** field that is used to associate a payment business policy with the listing."""

    business_policy_id: Optional[str] = Field(alias="businessPolicyId", default=None)
    "This field is used to add or change a payment business policy to use for the listing. If this field is used, none of the other fields in this object should be used since all payment settings are configured in the business policy instead. The [getPaymentPolicies](https://developer.ebay.com/api-docs/sell/account/resources/payment_policy/methods/getPaymentPolicies) method can be used to retrieve all payment business policies defined for a seller on an eBay marketplace."
    immediate_pay: Optional[bool] = Field(alias="immediatePay", default=None)
    '**Deprecated**: Immediate payment is no longer a seller setting, and this field no longer controls payment routing. eBay now determines whether immediate payment is required for each transaction type. For example, standard fixed-price listings and Motors listings with a deposit route buyers directly to checkout, while valid Commit to Buy cases (such as Freight, or Motors listings without a deposit request) continue to route to Commit to Buy. Any value submitted in this field is ignored.\n\nIf this field is submitted, the call still succeeds, and a warning is returned in the **warnings** array with the warning code `LSTNG_IMMEDIATE_PAY_DEPRECATED` and the message "Immediate pay is deprecated. eBay automatically determines whether immediate payment is required, and any provided value is ignored." This field will be retired in a future release and applications should stop sending this field.\n\n**Note**: This field is not applicable if the seller is using business policies.'
    motor_vehicle_deposit: Optional["UpdateListingMotorVehicleDepositInput"] = Field(
        alias="motorVehicleDeposit", default=None
    )
    "This object is used when the seller requires a deposit to secure the purchase of a motor vehicle. The settings under this object include the amount of the deposit, when the deposit is due, and when the full payment of the motor vehicle is due.\n\n**Note**: This object is not applicable if the seller is using business policies."
    payment_instructions: Optional[str] = Field(
        alias="paymentInstructions", default=None
    )
    "This field is used if the seller wants to add or modify instructions related to payment.\n\n**Notes**:\n- If this field is included, the text provided will overwrite existing payment instructions if defined in the listing.\n- This field is not applicable if the seller is using business policies.\n\n**Maximum length**: 500 characters."
    payment_methods: Optional[list[ListingPaymentMethod]] = Field(
        alias="paymentMethods", default=None
    )
    "This array is used to modify the list of offline payment methods for listings that support offline transactions. Use the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method to see the payment methods supported for a leaf category.\n\n**Notes**:\n- The full list of payment methods must be included in the array, and not just the new ones that are being added.\n- This array is not applicable if the seller is using business policies."


class UpdateListingProductCategoriesInput(BaseModel):
    """This type is used to add or modify the primary eBay category for the listing, and optionally, add or modify a secondary eBay category and/or eBay store categories. If a seller has an eBay store and does not specify a store primary category ID, eBay will automatically put that listing into the default *Other* category in the seller's eBay store."""

    primary_category_id: Optional[str] = Field(alias="primaryCategoryId", default=None)
    "This field is used if the seller wishes to change the eBay primary category of the listing. The [getCategoryTree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategoryTree) or [getCategorySubtree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategorySubtree) methods of the [Taxonomy API](https://developer.ebay.com/api-docs/sell/taxonomy/resources/methods) can be used to retrieve leaf category IDs. The **leafCategoryTreeNode** boolean field indicates which categories are leaf categories.\n\n**Note**: If the eBay primary category is being changed, it is recommended that the user check to see if the optional, recommended, and required aspects are different for that new category and to make adjustments as needed."
    secondary_category_id: Optional[str] = Field(
        alias="secondaryCategoryId", default=None
    )
    "This field is used if the seller wishes to add or change the eBay secondary category of the listing. The [getCategoryTree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategoryTree) or [getCategorySubtree](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getCategorySubtree) methods of the [Taxonomy API](https://developer.ebay.com/api-docs/sell/taxonomy/resources/methods) can be used to retrieve leaf category IDs. The **leafCategoryTreeNode** boolean field indicates which categories are leaf categories."
    store_primary_category_id: Optional[str] = Field(
        alias="storePrimaryCategoryId", default=None
    )
    "This field is used if the seller wishes to change the eBay store primary category of the listing. If this field was not specified during the original creation of the listing, the listing is placed in the default *Other* category of the seller's eBay store. The [getStoreCategories](https://developer.ebay.com/api-docs/sell/stores/resources/store/methods/getStoreCategories) method of the [Stores API Overview](https://developer.ebay.com/api-docs/sell/stores/overview.html) can be used to retrieve the unique store category IDs for the seller.\n\n**Note**: eBay Stores can have up to three levels of store categories. Listings must only be placed in a store's terminal categories."
    store_secondary_category_id: Optional[str] = Field(
        alias="storeSecondaryCategoryId", default=None
    )
    "This field is used if the seller wishes to add or change the eBay store secondary of the listing. This field is optional, but if specified, it must be a valid eBay store category ID. The [getStoreCategories](https://developer.ebay.com/api-docs/sell/stores/resources/store/methods/getStoreCategories) method of the [Stores API Overview](https://developer.ebay.com/api-docs/sell/stores/overview.html) can be used to retrieve the unique store category IDs for the seller.\n\n**Note**: eBay Stores can have up to three levels of store categories. Listings must only be placed in a store's terminal categories."


class UpdateListingProductIdentifiersInput(BaseModel):
    """This type is used to add or modify a Global Trade Item Number (GTIN) or an eBay product ID (ePID), and eBay will attempt to match to and leverage the product details of a product defined in eBay's product catalog. The user can directly provide the identifier of the eBay catalog product, or they can provide a GTIN value that can possibly be matched to an eBay catalog product. When an eBay catalog product is used, the product title, product description, item specifics, and stock photo defined for that product will update the active or scheduled listing."""

    ebay_product_id: Optional[str] = Field(alias="ebayProductId", default=None)
    "The unique identifier of an eBay catalog product. If this field is provided, the title, description, item specifics, and stock photo defined for that eBay product will be used in the resultant listing, overriding the seller provided information. The [search](https://developer.ebay.com/api-docs/commerce/catalog/resources/product_summary/methods/search) method of the **Catalog API** can be used to search for eBay catalog products and get their IDs."
    global_identifiers: Optional["UpdateListingGlobalProductIdentifiersInput"] = Field(
        alias="globalIdentifiers", default=None
    )
    "This object is used to add or modify a UPC, EAN, or ISBN value for a product, and optionally, try to match the value to an eBay catalog product so that the product details of that catalog product will be used to update an active or scheduled listing."
    include_ebay_product_details: Optional[bool] = Field(
        alias="includeEbayProductDetails", default=None
    )
    "This field controls whether or not an eBay catalog product is leveraged to update a listing with that catalog product's details, including product title, product description, item specifics, and stock photo. If you want to use an eBay catalog product to update your listing, you can either set this field to true or omit it entirely, as true is the default value. If you provide a GTIN (Global Trade Item Number) or eBay Product ID but do not want to use the corresponding eBay catalog product to update your listing, you must set this field to false.\n\n**Default value**: true"


class UpdateListingProductInput(BaseModel):
    """This type is used to add or modify common product details for the listing, including title, description, listing category, condition, product aspects, images, and more."""

    aspects: Optional[list[Optional["NameValuesPairInput"]]] = None
    "This array is used to update the existing set of name-value pairs that define the product aspects. The [getItemAspectsForCategory](https://developer.ebay.com/api-docs/sell/taxonomy/resources/category_tree/methods/getItemAspectsForCategory) method can be used to see which aspects are required, recommended, or optional for a leaf category. This method also returns typical values for an aspect name and will indicate if an aspect name supports multiple values or just one value. For a multiple-SKU listing, only the common aspects will be specified in this array, and the pivoting aspects (aka traits) will be specified at the item level.\n\n**Note**: If any changes are being made to product aspects, the full set of aspect name-value pairs that you wish to be on the listing must be included, and not just the aspects that are being added or modified.\n\n**Maximum value**: 65 characters for each aspect name and value"
    categories: Optional["UpdateListingProductCategoriesInput"] = None
    "This object is used to change the primary eBay category for the listing, and optionally, add or modify a secondary eBay category and/or eBay store categories."
    description: Optional[str] = None
    "This field is used to update the listing description. HTML markup and inline CSS can be used. However, a seller can not use any active content in their listing description. Active content includes animation or video via JavaScript, Flash, plug-ins, or form actions. All active content will be blocked/removed from a listing. Sellers are only allowed to provide links to product videos, freight shipping services, or other legally required information, and when providing these links in the listing description, the secure 'https' protocol must be used instead of 'http'. In addition, any valid links to sites outside of eBay should use the target=\"_blank\" attribute in the a href tag so a new browser window will be loaded when the link is clicked instead of buyers being redirected off of eBay.\n\n**Note**: If this field is used, all text provided in this field will completely overwrite the current listing description.\n\n**Maximum length**: 500,000 characters (including all markup tags/CSS)"
    image_urls: Optional[list[str]] = Field(alias="imageUrls", default=None)
    "This array is used to update the list of image URLs that will become photos in the listing's photo gallery. Most eBay categories support up to 24 photos per listing at no extra charge. The URLs used in this array must use 'https'. Either all eBay Picture Services (EPS) or all self-hosted picture URLs may be used in this array, but not a combination of both.\n\n**Notes**:\n- The full set of image URLs that you wish to be images in the listing must be included, and not just the images that are being added.\n- Most categories allow up to 24 images per listing"
    item_condition: Optional["UpdateListingItemConditionInput"] = Field(
        alias="itemCondition", default=None
    )
    "This object is used to change the condition of the item, to add or modify the condition description for a used item, or to make any changes to the condition descriptor data for a single trading cards listing."
    listing_compatibilities: Optional["UpdateListingItemCompatibilitiesInput"] = Field(
        alias="listingCompatibilities", default=None
    )
    "This object is used to add or update the list of motor vehicles or assemblies that are compatible with a Parts & Accessories item. This structured compatibility information helps buyers filter and find parts that are compatible with their specific vehicles. Year, Make, and Model are typical aspects used to identify a motor vehicle.\n\n**Note**: The maximum number of compatible vehicles allowed on a listing is 3000."
    motor_vehicle_identifier: Optional["UpdateListingMotorVehicleIdentifierInput"] = (
        Field(alias="motorVehicleIdentifier", default=None)
    )
    "This object is needed for motor vehicle listings and is used to add or change the Vehicle Identification Number (VIN) or the Vehicle Registration Mark (VRM) for the motor vehicle."
    title: Optional[str] = None
    "This field is used to update the product title displayed on the listing. If this field is used, the text in this field will overwrite the current listing title.\n\n**Maximum length**: 80 characters"
    video_ids: Optional[list[str]] = Field(alias="videoIds", default=None)
    "This array is used to add or replace a seller's video to the listing. A unique identifier for a seller's video is passed into this array to add a product video to the listing. Although a video can be added to a listing before it is in the `LIVE` state, the video won't be available for viewing in the listing until it does reach this state. To know more about the video upload process and various states for a video, see the [Media API documentation](https://developer.ebay.com/api-docs/sell/media/overview). To retrieve metadata on a video, the **videosByIds** query can be used.\n\n**Notes**:\n- Currently, only one video may be added to each listing.\n- If a video is already associated with a listing, but a new video ID is passed into this field, that video will replace the current one. To remove the current video and not add a new one, include this array as empty and the current video will be removed."


class UpdateListingProductSafetyInput(BaseModel):
    """This type is used to add or modify product safety information for an item, including product safety statements and pictograms. The [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method can be used to see which leaf categories require or recommend product safety information."""

    additional_information: Optional[str] = Field(
        alias="additionalInformation", default=None
    )
    "This free-form text field is used to add or modify additional product safety information that goes beyond what is expressed through the pictogram(s) and/or safety statements.\n\n**Notes**:\n- This field cannot be used without the **pictogramCodes** and/or **statementCodes** arrays.\n- If this field is included, the text in this field will overwrite the current additional info text if it exists for the listing.\n\n**Maximum length**: 120 characters"
    pictogram_codes: Optional[list[str]] = Field(alias="pictogramCodes", default=None)
    "This array is used to add or modify one to four product safety pictogram codes, and if successful, the pictogram(s) associated with these codes will be displayed on the View Item page. The [getProductSafetyLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getProductSafetyLabels) method can be used to get these codes, and this method will also return the URLs to the pictograms so that these pictograms can be previewed before adding them to a listing.\n\n**Note**: All pictogram codes that the seller wishes to associate with the listing should be included in this array, and not just the new ones that are being added."
    statement_codes: Optional[list[str]] = Field(alias="statementCodes", default=None)
    "This array is used to add or modify one to eight product safety statement codes, and if successful, the safety statements associated with these codes will be displayed on the View Item page. The [getProductSafetyLabels](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getProductSafetyLabels) method can be used to get these codes and the safety statements associated with them.\n\n**Note**: All statement codes that the seller wishes to associate with the listing should be included in this array, and not just the new ones that are being added."


class UpdateListingRegionalProductCompliancePoliciesInput(BaseModel):
    """This type is used to attach one or more (up to 6) country-specific product compliance policies."""

    country_policies: list["UpdateListingCountryPolicyInput"] = Field(
        alias="countryPolicies"
    )
    "This array is used to add or modify one or more country-specific product compliance policies.\n\n**Note**: All country-specific product compliance policies that the seller wants to be attached to the listing should be included in this array, and not just any new ones that are being added."


class UpdateListingRegionalTakebackPoliciesInput(BaseModel):
    """This type is used to add or change country-specific takeback policies. Each country may only have one specific takeback policy."""

    country_policies: list["UpdateListingCountryPolicyInput"] = Field(
        alias="countryPolicies"
    )
    "This array is used to specify a country-specific takeback policy. Each country may only have one country-specific takeback policy.\n\n**Note**: All country-specific takeback policies that the seller would like to apply to the listing must be included in this array, and not just the new policies being added."


class UpdateListingRegulatoryInput(BaseModel):
    """This type is used to add or modify various types of regulatory information for a listing, including energy efficiency labels, hazardous material information, product safety information, and more. Based on the listing category, sellers doing business in an EU country or Northern Ireland may be legally required to provide some of this regulatory information for listings."""

    document_ids: Optional[list[str]] = Field(alias="documentIds", default=None)
    "This array is used to attach one or more (up to 10) documents to the listing using their unique identifiers. The **Media API** is used to upload documents to a seller's account. See the [DocumentTypeEnum](https://developer.ebay.com/api-docs/commerce/media/types/api:DocumentTypeEnum) type of the **Media API** for the full list of supported document types.\n\n**Note**: The document ID values for all documents that the seller would like to attach to the updated listing must be included in this array, and not just the new ones that are being added."
    energy_efficiency_label: Optional["UpdateListingEnergyEfficiencyLabelInput"] = (
        Field(alias="energyEfficiencyLabel", default=None)
    )
    "This object is used to add or modify Energy Efficiency Label related information for such category types as appliances, smart phones, and tablets. Use the [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method to see which leaf categories require or recommend Energy Efficiency Label information."
    hazardous_material: Optional["UpdateListingHazardousMaterialInput"] = Field(
        alias="hazardousMaterial", default=None
    )
    "This object is used to add or modify hazardous material related information about a product, including pictograms and statements. Use the [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method to see which leaf categories require or recommend hazardous material information."
    manufacturer: Optional["UpdateListingManufacturerInput"] = None
    "This object is used to add a product manufacturer contact or to update any of the data currently associated with the product manufacturer that is already defined in the listing. As a part of General Product Safety Regulation (GPSR) requirements, sellers operating in, or shipping to EU-based countries or Northern Ireland are conditionally required to provide product manufacturer information in their eBay listings."
    product_safety: Optional["UpdateListingProductSafetyInput"] = Field(
        alias="productSafety", default=None
    )
    "This object is used to add or modify product safety related information about a product, including pictograms and statements. Use the [getRegulatoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getRegulatoryPolicies) method to see which leaf categories require or recommend product safety information."
    repair_index_score: Optional[float] = Field(alias="repairIndexScore", default=None)
    "This field is used to add or modify the manufacturer's repair index score for a product. This value should be between 0.1 (extremely difficult to fix) to 10 (extremely easy to fix). A maximum of one digit to the right of the decimal point may be used. 0 or 0.0 should never be used as values as this would indicate that the product is not repairable.\n\n**Minimum value**: 0.1\n**Maximum value**: 10.0"
    responsible_persons: Optional[list["UpdateListingResponsiblePersonInput"]] = Field(
        alias="responsiblePersons", default=None
    )
    "This array is used to add one or more (up to 5) responsible person contacts or to update any of the data currently associated with one or more of the responsible person entities that are already defined in the listing. As a part of General Product Safety Regulation (GPSR) requirements, sellers operating in, or shipping to EU-based countries or Northern Ireland are conditionally required to provide either the product manufacturer or responsible person(s) contact information in their eBay listings. This array is only necessary if the product manufacturer contact is not based in an EU country.\n\n**Note**: If the listing already has one or more responsible persons defined, all current data must be included in the array, even the data that is not changing."


class UpdateListingResponsiblePersonInput(BaseModel):
    """This type is used to add one or more responsible person contacts or to update any of the data currently associated with one or more of the responsible person entities that are already defined in the listing. As a part of General Product Safety Regulation (GPSR) requirements, sellers operating in, or shipping to EU-based countries or Northern Ireland are conditionally required to provide either the product manufacturer or responsible person(s) contact information in their eBay listings."""

    address: Optional["UpdateListingBusinessEntityAddressInput"] = None
    "This object is used to add or modify a street address for a responsible person."
    company_name: str = Field(alias="companyName")
    "This field is used to add or modify the company name associated with the responsible person.\n\n**Maximum length**: 100 characters"
    contact: Optional["UpdateListingBusinessEntityContactInput"] = None
    "This object is used to add or modify the phone number, email address, and/or the Contact/Support page URL for the responsible person. At least one of the three is required if a responsible person is supplied."
    person_types: list[str] = Field(alias="personTypes")
    "This array is required for each responsible person specified, and the only allowed value is `EU_RESPONSIBLE_PERSON`.\n**Max number of person types allowed**: 1."


class UpdateListingReturnTermsInput(BaseModel):
    """This object is used to add or modify a domestic return policy or an international return policy (if the seller ships internationally) that is to be used for the listing. This object also has a **businessPolicyId** field that is used to associate a return business policy with the listing, and that must be used instead of the other fields in this object if the seller's account is opted into business policies."""

    business_policy_id: Optional[str] = Field(alias="businessPolicyId", default=None)
    "This field is used to add or change a return business policy to use for the listing. If this field is used, none of the other fields in this object should be used since all return policy settings are configured in the business policy instead. The [getReturnPolicies](https://developer.ebay.com/api-docs/sell/account/resources/return_policy/methods/getReturnPolicies) method can be used to retrieve all return business policies defined for a seller on an eBay marketplace."
    domestic_return_terms: Optional["UpdateListingReturnTermsOptionsInput"] = Field(
        alias="domesticReturnTerms", default=None
    )
    "This object is used to modify the seller's domestic return policy for a listing, which includes whether or not the seller accepts returns for the item and the duration of the return period.\n\n**Notes**:\n- If the listing only has a domestic return policy set up, but the item is shipped internationally, the settings in this object will also apply to international returns.\n- This object is not applicable if the seller is using business policies."
    international_return_terms: Optional["UpdateListingReturnTermsOptionsInput"] = (
        Field(alias="internationalReturnTerms", default=None)
    )
    "This object is used to add or modify the seller's international return policy for a listing, which includes whether or not the seller accepts returns for the item and the duration of the return period.\n\n**Note**: This object is not applicable if the seller is using business policies."
    return_instructions: Optional[str] = Field(alias="returnInstructions", default=None)
    "This free-form text field is used to add or modify details about a seller's return policy. Currently, this field is only supported on the EBAY_DE, EBAY_AT, EBAY_FR, EBAY_IT, and EBAY_ES marketplaces.\n\n**Notes**:\n- If this field is included, the text provided will overwrite existing return instructions if defined in the listing.\n- This field is not applicable if the seller is using business policies.\n\n**Maximum length**: 8000 (for EBAY_DE, EBAY_AT); 5000 (for EBAY_FR, EBAY_IT, EBAY_ES)"


class UpdateListingReturnTermsOptionsInput(BaseModel):
    """This type is used to add or modify the seller's domestic or international return policy for a listing, which includes whether or not the seller accepts returns for the item and the duration of the return period."""

    refund_method: Optional[ListingRefundMethod] = Field(
        alias="refundMethod", default=None
    )
    "This field specifies the refund method that will be used if the buyer returns the item. This field must be included if the seller accepts returns for the item. Currently, the only supported value for this field is `MONEY_BACK`.\n\n**Note**: Although `MONEY_BACK_OR_REPLACEMENT` is defined in the schema, replacement items are not currently supported in Returns flow, so `MONEY_BACK` is the only option."
    return_accepted: Optional[bool] = Field(alias="returnAccepted", default=None)
    "This field is used to indicate whether or not the seller accepts returns for the item. This field set to 'true' if the seller accepts returns for the item or 'false' if the seller does not accept returns for the item."
    return_duration: Optional[ListingTimeDuration] = Field(
        alias="returnDuration", default=None
    )
    "This field specifies the amount of time the buyer has to return an item. The return duration begins when the item is marked 'delivered' at the buyer's specified ship-to location. This field must be included if the seller accepts returns for the item, and sets the number of days that a buyer has to return the item for a full refund. Supported values are `DAYS_14`, `DAYS_30`, and `DAYS_60`. The supported return periods can vary by category (with `DAYS_14` limited to just a few categories), and the [getReturnPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getReturnPolicies) method of the **Metadata API** can be used to see the supported return periods for a category."
    return_shipment_invoicee: Optional[str] = Field(
        alias="returnShipmentInvoicee", default=None
    )
    "This field specifies either the buyer or the seller as the party who pays for return shipping charges. This field must be included if the seller accepts returns for the item, and specifies the person responsible for return shipping costs if the item is returned due to a buyer remorse. See [`Invoicee`] for the list of supported enumeration values. The seller is always responsible for return shipping costs when an item is being returned due to a Significantly not as described (SNAD) issue."


class UpdateListingSellerContactHoursInput(BaseModel):
    """This type is used to specify the days and times when a seller may be contacted regarding a classified ad listing. This object is used by the **primarySellerContactHours** and **secondarySellerContactHours** objects and the days specified here should not overlap between the two."""

    any_time: Optional[bool] = Field(alias="anyTime", default=None)
    "This field can be included and set to 'true' if the seller is available the full 24 hours on the days specified through the **supportOnDays** field. If this field is set to 'true', the **supportHoursStartAt** and **supportHoursEndAt** fields should not be used."
    support_hours_end_at: Optional[str] = Field(alias="supportHoursEndAt", default=None)
    "This field is used to indicate the end time of support hours for the days specified through the **supportOnDays** field. Military time should be used here and times should be on the hour or half hour (e.g. 9:00, 9:30, etc.). The **supportHoursStartAt** and **supportHoursEndAt** fields are always used together and the **supportHoursEndAt** value should always be later than the **supportHoursStartAt** value.\n\n**Note**: If the **anyTime** is set to `true`, the **supportHoursStartAt** and **supportHoursEndAt** fields should not be used."
    support_hours_start_at: Optional[str] = Field(
        alias="supportHoursStartAt", default=None
    )
    "This field is used to indicate the start time of support hours for the days specified through the **supportOnDays** field. Military time should be used here and times should be on the hour or half hour (e.g. 9:00, 9:30, etc.). The **supportHoursStartAt** and **supportHoursEndAt** fields are always used together and the **supportHoursStartAt** value should always be earlier than the **supportHoursEndAt** value.\n\n**Note**: If the **anyTime** is set to `true`, the **supportHoursStartAt** and **supportHoursEndAt** fields should not be used."
    support_on_days: Optional[ListingDaysCode] = Field(
        alias="supportOnDays", default=None
    )
    "This field is used to specify the block of days that the support hours will apply to. See [`ListingDaysCode`] for the list of supported enumeration values."


class UpdateListingSellerContactInput(BaseModel):
    """This type is used for classified ad listings, and provides contact information for the seller, including days and hours when the seller accepts inquiries from potential buyers."""

    address_line_1: Optional[str] = Field(alias="addressLine1", default=None)
    "The first line of the street address of the seller."
    address_line_2: Optional[str] = Field(alias="addressLine2", default=None)
    "The second line of the seller's street address. This field is not always used, but can be used for secondary address information such as 'Suite Number' or 'Apt Number'."
    contact_by_email_enabled: Optional[bool] = Field(
        alias="contactByEmailEnabled", default=None
    )
    "This field is used to indicate whether potential buyers can contact the seller via email. A value of 'true' in this field indicates that potential buyers can contact the seller of the listing via email."
    country: Optional[CountryAlpha2Code] = None
    "Two-letter [ISO 3166 Country Codes](https://www.iso.org/iso-3166-country-codes.html) to indicate which country the seller is located."
    county: Optional[str] = None
    "The county where the seller resides."
    phone: Optional[str] = None
    "The seller's phone number."
    primary_seller_contact_hours: Optional["UpdateListingSellerContactHoursInput"] = (
        Field(alias="primarySellerContactHours", default=None)
    )
    "This object is used to add or modify the seller's primary support days and hours. This will generally be used to show support hours on weekdays. This object should always be provided to let potential buyers know when the seller may be contacted."
    secondary_seller_contact_hours: Optional["UpdateListingSellerContactHoursInput"] = (
        Field(alias="secondarySellerContactHours", default=None)
    )
    "This object is used to provide the seller's secondary support days and hours. This will generally be used to show support hours on weekends if the support hours vary on weekends."


class UpdateListingShippingOptionsInput(BaseModel):
    """This type is used to modify information on domestic and international shipping, including the shipping cost type used (flat vs. calculated) and the shipping service options available to ship the item. There is also a field to add or change a shipping rate table to use against the listings and fields to add or change a shipping discount."""

    combined_shipping_rule_id: Optional[str] = Field(
        alias="combinedShippingRuleId", default=None
    )
    "This field is included to add, change or remove a specific flat or calculated shipping discount for the listing. The numeric identifier for the shipping discount is passed into this field. The [GetShippingDiscountProfiles](https://developer.ebay.com/devzone/xml/docs/Reference/eBay/GetShippingDiscountProfiles.html) call can be used to retrieve the numeric IDs of the shipping discounts defined for the seller's account. The shipping cost type must match the shipping discount type being enabled or the shipping discount will not be active in the listing.\n\n**Note**: To remove the existing combined shipping rule, include this field and leave value as empty."
    cost_type: Optional[ListingShippingType] = Field(alias="costType", default=None)
    "This field is used to change the shipping cost type for locations within marketplace and outside of marketplace shipping. Note that all of the specified shipping services should support the shipping cost type specified here.\n\n**Note**: To specify local pick only option for listings, set this field to `NOT_SPECIFIED`."
    package_handling_cost: Optional[str] = Field(
        alias="packageHandlingCost", default=None
    )
    "This field is included to add, modify, or remove a flat-rate handling cost for shipping. This cost is in addition to whatever the final shipping cost is based on the buyer's location and selected shipping service option.\n\n**Note**: To remove the existing package handling cost, include this field and set value to `0.0`."
    promotional_shipping: Optional[bool] = Field(
        alias="promotionalShipping", default=None
    )
    "This field is used to enable or disable a seller's promotional shipping discount for the listing. A seller can only have one promotional shipping discount active on a marketplace. The [getCombinedShippingRules](https://developer.ebay.com/api-docs/sell/account/v2/resources/combined_shipping_rules/methods/getCombinedShippingRules) method can be used to retrieve the details of the promotional shipping discount, and the [createPromotionalShippingRule](https://developer.ebay.com/api-docs/sell/account/v2/resources/combined_shipping_rules/methods/createPromotionalShippingRule) or [updatePromotionalShippingRule](https://developer.ebay.com/api-docs/sell/account/v2/resources/combined_shipping_rules/methods/updatePromotionalShippingRule) methods can be used to add/modify the promotional shipping discount."
    shipping_rate_table_id: Optional[str] = Field(
        alias="shippingRateTableId", default=None
    )
    "This field is included to add, change or remove a location within marketplace and outside of marketplace shipping rate table for the listing. Shipping rate tables let sellers customize flat-rate shipping costs based on buyer's location and selected shipping service level. The numeric identifier for the shipping rate table is passed into this field. The numeric IDs for a seller's shipping rate tables can be retrieved with the [getRateTables](https://developer.ebay.com/api-docs/sell/account/resources/rate_table/methods/getRateTables) method, and details on a specific shipping rate table can be retrieved with the [getRateTable](https://developer.ebay.com/api-docs/sell/account/v2/resources/rate_table/methods/getRateTable) method. The [updateShippingCost](https://developer.ebay.com/api-docs/sell/account/v2/resources/rate_table/methods/updateShippingCost) method can be used to modify the shipping costs for a shipping rate table.\n\n**Note**: The shipping cost type must be set to flat-rate to use a shipping rate table.\n\n**Note**: To remove the existing shipping rate table, include this field and leave value as empty."


class UpdateListingShippingPackageSpecificationsInput(BaseModel):
    """This type is used to add or modify information about the shipping package that will be used to ship the item, and includes package type, weight, and dimensions."""

    irregular_package: Optional[bool] = Field(alias="irregularPackage", default=None)
    "This field should be included if the seller wants to mark the shipping package as irregular size or if the seller wishes to undo this setting. A shipping carrier may charge additional handling fees for an irregular package."
    measurement_system: Optional[MeasurementSystem] = Field(
        alias="measurementSystem", default=None
    )
    "The measurement system used by the marketplace for the package dimensions and weight. If the value is not supplied, the default measurement system for the marketplace will be used. See [`MeasurementSystem`] for the list of supported enumeration values."
    package_dimensions: Optional["UpdateListingPackageDimensionsInput"] = Field(
        alias="packageDimensions", default=None
    )
    "This object is used to add or modify the dimensions of the shipping package."
    package_type: Optional[ListingPackageType] = Field(
        alias="packageType", default=None
    )
    "This field is used to change the type of package used to ship the item. See [`ListingPackageType`] for the list of supported enumeration values."
    package_weight: Optional["UpdateListingPackageWeightInput"] = Field(
        alias="packageWeight", default=None
    )
    "This object is used to add or modify the weight of the shipping package. The weight of the shipping package is required when the listing is using the calculated shipping cost type."


class UpdateListingShippingServiceInput(BaseModel):
    """This type is used to modify the list of domestic or international shipping service options that are available to the buyer for shipment of the item, and the costs associated with using each one. Each available shipping service option is identified through the **shippingServiceCode** field."""

    additional_unit_shipping_cost: Optional[str] = Field(
        alias="additionalUnitShippingCost", default=None
    )
    "This field adds or modifies the flat-rate shipping cost to ship each additional unit of the item using the corresponding shipping service. This field is required for multiple-quantity, fixed price listings using flat-rate shipping. The cost specified in this field must be the same or lower than the cost specified in the **shippingCost** field, with the idea being that multiple quantities of the line item might be shipped in the same shipping package, decreasing the per-unit cost for shipping."
    included_ship_to_locations: Optional[list["ListingShippingLocationInput"]] = Field(
        alias="includedShipToLocations", default=None
    )
    "This array is used to add or modify the list of geographical regions or individual countries that the corresponding international shipping service operates in.\n\n**Note**: The full list of shipping locations must be included with each update operation, and not just the ones that are being added."
    rank: Optional[int] = None
    "The integer value specified here controls the order in which the corresponding shipping service will be displayed in the View Item page. This should be a positive integer from 1 to 4 for a shipping service that ships within the marketplace or from 5 to 9 for a shipping service that ships outside of marketplace. A rank value of '1' means it is the first shipping option displayed in the View Item page. If this field is not used, the rank and hence order of the shipping services will depend on the order they are specified under the **shippingServices** array."
    shipping_cost: Optional[str] = Field(alias="shippingCost", default=None)
    "This field adds or modifies the flat-rate shipping cost to ship one unit of the item using the corresponding shipping service. This field is required for each shipping service if flat-rate shipping is being used. This field must still be included and set to '0.0' if the corresponding shipping service is offered free of charge to the buyer."
    shipping_service_code: Optional[str] = Field(
        alias="shippingServiceCode", default=None
    )
    "This field identifies the domestic or international shipping service and is required for each specified shipping service. Use the [getShippingServices](https://developer.ebay.com/api-docs/sell/metadata/resources/shipping:marketplace/methods/getShippingServices) method to retrieve the full list of domestic and international shipping services supported on a marketplace. The enumeration values representing each shipping service option are returned in the [shippingServices.shippingService](https://developer.ebay.com/api-docs/sell/metadata/resources/shipping:marketplace/methods/getShippingServices#response.shippingServices.shippingService) fields of the **getShippingServices** response."


class UpdateListingShippingTermsInput(BaseModel):
    """This type is used to modify information about where the item can be shipped, the shipping cost type, the shipping services offered, the handling time, applicable shipping discounts, and more."""

    business_policy: Optional["UpdateShippingBusinessPolicyInput"] = Field(
        alias="businessPolicy", default=None
    )
    "This object is used to add or change the fulfillment business policy to use for the listing and/or to override the shipping costs for one or more shipping service options defined in the shipping business policy. If this object is used, none of the other fields in this object should be used since all shipping settings are configured in the business policy instead. The [getFulfillmentPolicies](https://developer.ebay.com/api-docs/sell/account/resources/fulfillment_policy/methods/getFulfillmentPolicies) method can be used to retrieve all fulfillment business policies defined for a seller on an eBay marketplace."
    buyer_responsible_for_shipping: Optional[bool] = Field(
        alias="buyerResponsibleForShipping", default=None
    )
    "This field is only applicable to motor vehicle listings and indicates if the buyer is responsible for shipping or picking up the purchased vehicle.\n\n**Note**: This field is not applicable if business policies are being used by the seller."
    excluded_ship_to_locations: Optional[list["ListingShippingLocationInput"]] = Field(
        alias="excludedShipToLocations", default=None
    )
    "This array is used to add or modify locations where the seller will not ship the item. The values specified in this array can be continents, geographical regions, countries, or special locations within the marketplace. The **excludedShipToLocations** and **includedShipToLocations** lists should not contradict one another. If there is a contradiction between the shipping exclusions and inclusions, the exclusion usually takes precedence. This means if a location is both included and excluded, it will be treated as excluded.\n\n**Notes**:\n- The entire array of excluded shipping locations must be included for an update, and not just locations that are being added.\n- This array is not applicable if business policies are being used by the seller."
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration", default=None
    )
    "This field indicates how many business days that the seller needs to ship the item after payment is made by the buyer. The handling time is required by most categories. Top-rated sellers typically set the handling time to 0 or 1 day, but longer handling times are supported.\n\n**Note**: This field is not applicable if business policies are being used by the seller."
    included_ship_to_locations: Optional[list["ListingShippingLocationInput"]] = Field(
        alias="includedShipToLocations", default=None
    )
    "This array is used to add or modify locations where the seller will ship the item. The values specified in this array can be continents, geographical regions or countries. The **excludedShipToLocations** and **includedShipToLocations** lists should not contradict one another. If there is a contradiction between the shipping exclusions and inclusions, the exclusion usually takes precedence. This means if a location is both included and excluded, it will be treated as excluded.\n\n**Notes**:\n- The entire array of shipping locations must be included for an update, and not just locations that are being added.\n- This array is not applicable if business policies are being used by the seller."
    marketplace_shipping_options: Optional["UpdateListingShippingOptionsInput"] = Field(
        alias="marketplaceShippingOptions", default=None
    )
    "This object is used to modify information on shipping options local to the country of the marketplace, including the shipping cost type used (flat vs. calculated). There is also a field to add or change a shipping rate table to use against the listings and fields to add or change a shipping discount.\n\n**Note**: This object is not applicable if business policies are being used by the seller."
    non_marketplace_shipping_options: Optional["UpdateListingShippingOptionsInput"] = (
        Field(alias="nonMarketplaceShippingOptions", default=None)
    )
    "This object is used to modify information on shipping options not local to the country of the marketplace, including the shipping cost type used (flat vs. calculated). There is also a field to specify a shipping rate table to use against the listings and fields to add or change a shipping discount.\n\n**Note**: This object is not applicable if business policies are being used by the seller."
    shipping_services: Optional[list["UpdateListingShippingServiceInput"]] = Field(
        alias="shippingServices", default=None
    )
    "This field is used to provide information of shipping services that are available to the buyer for shipment of the item, and the costs associated with using each one. Each available shipping service option is identified through the **shippingServiceCode** field.\n\n**Notes**:\n- A total of 10 shipping service options may be specified, with up to five of them being domestic shipping services within the country of the marketlace and up to five of them being international shipping services originating outside of the country of the marketplace.\n- This array is not needed if business policies are being used by the seller."


class UpdateListingTaxTermsInput(BaseModel):
    """This type is used to add or modify various tax information, including VAT rates, sales tax rates tor US territories and Canadian provinces, and special tax category codes."""

    sales_tax_applicable_to_shipping: Optional[bool] = Field(
        alias="salesTaxApplicableToShipping", default=None
    )
    "This field is included and set to 'true' if the seller wants the sales tax rate for the jurisdiction to apply to the cumulative amount of item cost and shipping charges, or set to 'false' if the seller does not want sales tax to apply to shipping charges. This field is only applicable if the **salesTaxPercentage** and **salesTaxJurisdictionId** fields are also set."
    sales_tax_jurisdiction_id: Optional[str] = Field(
        alias="salesTaxJurisdictionId", default=None
    )
    "This field is used to specify a US territory or a Canadian province that will be charged the sales tax rate specified in the **salesTaxPercentage** field. The supported US territories are `AS` (America Samoa), `GU` (Guam), `MP` (Northern Mariana Islands), `PW` (Palau), and `VI` (US Virgin Islands). The two-letter codes for Canadian provinces can be found here on the [Government of Canada](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/completing-slips-summaries/financial-slips-summaries/return-investment-income-t5/provincial-territorial-codes.html) website.\n\n**Note**: Sales tax rates are only applicable on the EBAY_US, EBAY_CA and EBAY_CAFR marketplaces."
    sales_tax_percentage: Optional[str] = Field(
        alias="salesTaxPercentage", default=None
    )
    "This field is used along with **salesTaxJurisdictionId** field to set or modify the sales tax rate for a specific US territory or a Canadian province. The percentage set here will be applied to sale price as the sales tax for the order line item. The value passed in is stored with a precision of 1 digits after the decimal point.\n\n**Note**: Sales tax rates are only applicable on the EBAY_US, EBAY_CA and EBAY_CAFR marketplaces."
    sales_tax_table_used: Optional[bool] = Field(
        alias="salesTaxTableUsed", default=None
    )
    "This field is included and set to 'true' if the seller has an account level sales tax table set up and wishes to use the sales tax rates set up in that table. If this field is set to 'true', the values contained in the other sales tax fields (if set) in this object will be overridden by the values set in the sales tax table."
    third_party_tax_category_code: Optional[str] = Field(
        alias="thirdPartyTaxCategoryCode", default=None
    )
    "This field is used to provide a special category of tax such as a recycling fee or disposal tax."
    vat_percentage: Optional[str] = Field(alias="vatPercentage", default=None)
    "This field is used to set or modify the VAT (Value-added Tax) percentage rate that will be charged to buyers when an item is purchased from the listing. VAT is not applicable to all countries, including the US. Allowed VAT percentage rates can vary by region/country, so sellers should be aware of the rates they are legally required/allowed to charge, and they are responsible for charging the correct VAT rate. Only one digit is allowed to the right of the decimal point."
    vat_recognized_business_seller: Optional[bool] = Field(
        alias="vatRecognizedBusinessSeller", default=None
    )
    "This field should be included and set to 'true' if the seller is registered on the listing site as a Business Seller and intends to use listing features that are offered to business users only. This field must be included and set to 'true' if the **vatRestrictedToBusinessUser** field is also included and set to 'true'."
    vat_restricted_to_business_user: Optional[bool] = Field(
        alias="vatRestrictedToBusinessUser", default=None
    )
    "This field is included and set to 'true' if a business seller wishes to make the listing exclusively available to potential buyers registered on eBay as business users. This feature is only applicable to business sellers residing in Germany, Austria, or Switzerland who are listing in a B2B VAT-enabled category on the eBay Germany (EBAY_DE), Austria (EBAY_AT), or Switzerland (EBAY_CH) marketplaces. To set this field as 'true', the **vatRecognizedBusinessSeller** field must also be included and set to 'true'."


class UpdateListingTermsInput(BaseModel):
    """This type is used to add or modify listing terms details for the listing, including listing duration, item location, return policy, fulfillment terms, and more."""

    ads_seller_contact: Optional["UpdateListingSellerContactInput"] = Field(
        alias="adsSellerContact", default=None
    )
    "This object is used for classified ad listings, and adds or modifies contact information for the seller, including days and hours when the seller accepts inquiries from potential buyers."
    best_offer_terms: Optional["UpdateListingBestOfferTermsInput"] = Field(
        alias="bestOfferTerms", default=None
    )
    "This object is used if the seller wishes to make changes to **Best Offer** settings, including enabling or disabling the Best Offer feature, or to add, modify, or remove the auto-accept and auto-reject thresholds."
    buyer_restrictions: Optional["UpdateListingBuyerRestrictionsInput"] = Field(
        alias="buyerRestrictions", default=None
    )
    "This object is used to disable or enable a seller's account-level buyer restrictions and/or set or modify a quantity limit per buyer threshold for a multiple-quantity, fixed price listing."
    charity: Optional["UpdateListingCharityInput"] = None
    "This object is used if the seller wishes to make the listing a charitable listing, or if a charity is already set up, this object is used to change the charitable organization and/or the donation percentage per sale.\n\n**Note**: eBay for Charity is only supported on the eBay US, eBay UK, eBay Germany, and eBay Canada marketplaces."
    custom_policies: Optional["UpdateListingCustomPoliciesInput"] = Field(
        alias="customPolicies", default=None
    )
    "This object is used to add or modify global or country-specific product compliance and/or takeback policies for a listing."
    fulfillment_terms: Optional["UpdateListingFulfillmentTermsInput"] = Field(
        alias="fulfillmentTerms", default=None
    )
    "This object is used to modify details on how the item will be delivered to the buyer. The data under this object includes available shipping services, ship-to and excluded shipping locations, shipping costs, package details, and more. This object also has a **businessPolicyId** field that is used to associate a fulfillment business policy with the listing, and that must be used instead of the other fields in this object if the seller's account is opted into business policies."
    hide_participation: Optional[bool] = Field(alias="hideParticipation", default=None)
    "This field can be included and set to 'true' if the seller wishes to make the listing private. With private listings, the eBay user and feedback scores for bidders and buyers are obfuscated to everyone except for the seller. If the scheduled or active listing is currently marked as a private listing and the seller does not wish to keep this setting, this field should be included and set to 'false'."
    international_site_visibility: Optional[list[CrossBorderTradingRegion]] = Field(
        alias="internationalSiteVisibility", default=None
    )
    "This array can be used if the seller wishes to add or modify site visibility settings. With site visibility, sellers can choose to actively display their listing on one or more other eBay marketplaces for a small fee. Currently, this feature can only be used on the EBAY_US, EBAY_CA, EBAY_GB, and EBAY_IE marketplaces. EBAY_US and EBAY_CA listings can specify `UNITED_KINGDOM` in this array to have their listing displayed on the EBAY_GB and EBAY_IE marketplaces, and EBAY_GB and EBAY_IE listings can specify `NORTH_AMERICA` in this array to have their listing display on the EBAY_US and EBAY_CA marketplaces."
    item_location: Optional["UpdateListingItemLocationInput"] = Field(
        alias="itemLocation", default=None
    )
    "This object is used to change the actual physical location of the item(s) in this listing. The **country** field is always required, and then either the **location** or **postalCode** must be provided, but not necessarily both."
    lifecycle_terms: Optional["UpdateListingLifecycleTermsInput"] = Field(
        alias="lifecycleTerms", default=None
    )
    "This object is used to change the duration of the listing, and can also be used to modify the future date when a scheduled listing will become active."
    local_listing_distance: Optional["UpdateListingLocalDistanceInput"] = Field(
        alias="localListingDistance", default=None
    )
    "This object is used to add or modify the radius for a Motors Local Listing. The value supplied in the **distance** field sets the radius of the area in which the vehicle will be available and exposed to interested local buyers. The seller's supplied **postalCode** or **location** field value will be used as the center point for this radius. You can use the [getMotorsListingPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getMotorsListingPolicies) method of the **Metadata API** to get the supported listing distance values for a leaf category. Seller provide the unit of measurement for the **distance** value through the **distanceUnit** field."
    lot_size: Optional[int] = Field(alias="lotSize", default=None)
    "This field is needed to modify the lot size for the lot-enabled listing. With lot-enabled listing, the seller is selling a set of two or more similar/related items as a part of one listing. An example of a lot listing might be a collection of children's clothes. The value specified in this field will be the number of distinct items in the lot. Not all leaf categories support lot listings, and the [getCategoryPolicies](https://developer.ebay.com/api-docs/sell/metadata/resources/marketplace/methods/getCategoryPolicies) method can be used to see which leaf categories do support lot listings.\n\n**Minimum value**: 2\n**Maximum value**: 450,000"
    mapping_reference_id: Optional[str] = Field(
        alias="mappingReferenceId", default=None
    )
    "A reference identifier used to attribute the source of data across API families. This ID is returned in the response of the **listingPreviewsCreationTaskById** query of the **Inventory Mapping API**. To ensure continuity and traceability of the data flow, it is strongly recommend that you include this reference ID in any create, update, or relist mutation. Using this ID associates any mutations with the listing preview referenced to create or update the listing.\n\n**Maximum length**: 25"
    payment_terms: Optional["UpdateListingPaymentTermsInput"] = Field(
        alias="paymentTerms", default=None
    )
    "This object is used to modify payment terms and information for the listing, including offline payment methods and motor vehicle deposit information. This object also has a **businessPolicyId** field that is used to associate a payment business policy with the listing, and that must be used instead of the other fields in this object if the seller's account is opted into business policies. This object is optional for sellers not opted into business policies."
    regulatory: Optional["UpdateListingRegulatoryInput"] = None
    "This object is used to add or modify various types of regulatory information for a listing, including energy efficiency labels, hazardous material information, product safety information, and more. Based on the listing category, sellers doing business in an EU country or Northern Ireland may be legally required to provide some of this regulatory information for listings."
    return_terms: Optional["UpdateListingReturnTermsInput"] = Field(
        alias="returnTerms", default=None
    )
    "This object is used to modify a domestic return policy and/or an international return policy (if the seller ships internationally) that is to be used for the listing. This object also has a **businessPolicyId** field that is used to associate a return business policy with the listing, and that must be used instead of the other fields in this object if the seller's account is opted into business policies. With the exception of a few categories, listings generally require return policies even if the seller's *return policy* is to not accept returns."
    seller_custom_data: Optional[str] = Field(alias="sellerCustomData", default=None)
    "This field is used by the seller to add or modify custom, application-specific data associated with the listing. The string specified here is stored by eBay with the listing but it is not used by eBay in any way other than that.\n\n**Note**: If this field is included, the text provided will overwrite the custom data text that is currently associated with the listing.\n\n**Maximum length**: 32"
    tax_terms: Optional["UpdateListingTaxTermsInput"] = Field(
        alias="taxTerms", default=None
    )
    "This object is used to add or modify various tax information, including VAT rates, sales tax rates to US territories and Canadian provinces, and special tax category codes."
    visual_enhancements: Optional["UpdateListingVisualEnhancementsInput"] = Field(
        alias="visualEnhancements", default=None
    )
    "This object is used to enable or disable Bold Title or Gallery Plus listing upgrades, or to add, modify, or remove a Subtitle. Each of these listing upgrades will incur a small fee.\n\n**Note**: If any of these listing upgrades are currently active on the listing but the seller chooses to disable one or more of them, the seller will generally not receive a refund against the fee that was charged for these listing upgrades when they were first added to the listing."


class UpdateListingVariationImagesVaryByTraitInput(BaseModel):
    """This type is used to identify or modify the main trait by which SKUs within a multiple-variation listing differ, and to provide image URLs demonstrating the variations of this trait for each item variation."""

    trait_name: str = Field(alias="traitName")
    "The trait name by which pictures of the item variations vary. The specified trait will be used to determine which images to display when a buyer selects a variation in the View Item page. For example, if the trait is 'Color', then a corresponding product image in the **traitValueImages** array will be displayed when that color is selected in the View Item page. The trait name specified here must be one of the variation traits specified in the **variationTraits** array.\n\n**Maximum length**: 65 characters"
    trait_value_images: list["UpdateListingVariationTraitValueImageInput"] = Field(
        alias="traitValueImages"
    )
    "This array is used to provide an array of one or more image URLs for each available value of the trait. So, if the trait is 'Color', each of the available colors would be specified through the **traitValue** field, and then each color would have at least one image URL specified through the *traitImageUrls** array.\n\n**Note**: The full list of trait value images must be included in this array, and not just the ones that are being added."


class UpdateListingVariationsInput(BaseModel):
    """This type is used to add or modify name-value pairs for the traits where each SKU within a multiple-SKU listing differs, such as 'Color' and 'Size'. Each available color and each available size will be listed through the **variationTraits** array. If the listing featured t-shirts, each variation within that listing would have a unique color and size combination such as 'Blue, Large'."""

    images_vary_by_trait: Optional["UpdateListingVariationImagesVaryByTraitInput"] = (
        Field(alias="imagesVaryByTrait", default=None)
    )
    "This object identifies the main trait by which variations differ, and provides image URLs demonstrating the variations of this trait for each variation. For example, the varying trait may be 'Color', and image URLs would be provided showcasing the different color of each variation."
    variation_trait_renames: Optional[
        list["UpdateListingVariationTraitRenameInput"]
    ] = Field(alias="variationTraitRenames", default=None)
    "This array is used to rename existing variation traits (such as `Size`) in place, without having to delete and recreate the variations or resend the full set of variation traits and values. Each array member identifies an existing trait through the **name** field and provides the new trait name through the **newName** field. For example, a trait named `Size` can be renamed to `EU Size`.\n\n**Note**: This field cannot be used in the same request as `variationTraits`.\n\n**Maximum number of trait renames**: 5"
    variation_traits: Optional[list["NameValuesPairInput"]] = Field(
        alias="variationTraits", default=None
    )
    "This array provides the names of the varying traits and the available values for each of these traits. For example, one trait might be 'Color', and all of the available colors would be specified in the corresponding **values** array. Another trait might be 'Size', and all of the available sizes would be specified in the corresponding **values** array. If the multiple-SKU listing has two varying traits such as 'Color' and 'Size', each variation would have a different combination of each of these traits, such as a 'Large, Red' shirt.\nThe [getItemAspectsForCategory](https://developer.ebay.com/api-docs/commerce/taxonomy/resources/category_tree/methods/getItemAspectsForCategory) method of the **Taxonomy API** can be used to retrieve aspects that are optional, recommended or required for a specific category. The [fetchItemAspects](https://developer.ebay.com/api-docs/commerce/taxonomy/resources/category_tree/methods/fetchItemAspects) method in the **Taxonomy API** works similarly but is processed asynchronously and provides optional, recommended or required aspects every leaf category on an eBay marketplace. The [fetchItemAspects](https://developer.ebay.com/api-docs/commerce/taxonomy/resources/category_tree/methods/fetchItemAspects) method can be paired up with the **Taxonomy SDK** to help maintain an up-to-date list of aspects for each leaf category.\n\n**Note**: The full list of all variation traits and values must be included in this array, and not just the ones that are being added.\n\n**Maximum number of traits**: 5\n**Maximum number of values per trait**: 50\n**Maximum length of each trait name and value**: 65 characters"


class UpdateListingVariationTraitRenameInput(BaseModel):
    """This type is used to identify an existing variation trait by its name and rename it through the **newName** field."""

    name: str
    "Existing variation trait name to match on the listing.\n\n**Maximum length**: 65 characters"
    new_name: Optional[str] = Field(alias="newName", default=None)
    "The new name for the trait. For example, if the existing trait **name** is `Size`, this value could be `EU Size`.\n\n**Note**: Specify this field to rename the trait. If it is omitted, the trait name is not changed.\n\n**Maximum length**: 65 characters"


class UpdateListingVariationTraitValueImageInput(BaseModel):
    """This type is used to provide an array of one or more image URLs for each available value of the trait. So, if the trait is 'Color', each of the available colors would be specified through the **traitValue** field, and then each color would have at least one image URL specified through the **traitImageUrls** array."""

    trait_image_urls: list[str] = Field(alias="traitImageUrls")
    "An array of one or more images that demonstrate the corresponding **traitValue**. For example, if the **traitName** is 'Color' and the **traitValue** is 'Red', the image(s) would show a red variation of the product. Depending on the product, one image per variation may be enough, but multiple images may be specified for each **traitValue**. For example, it is possible that a seller would want to show the front and back of each shirt in each color.\n\n**Notes**:\n= The full list of image URLs must be included in this array, and not just the ones that are being added.\n- All images, whether they are hosted by eBay Picture Server (EPS) or self-hosted, must comply with eBay picture requirements. eBay Picture Server (EPS) and self-hosted picture URLs should not be mixed, and all URLs must use 'https' and not 'http'.\n\n**Maximum number of images per trait value**: 12."
    trait_value: str = Field(alias="traitValue")
    "The trait value of the corresponding image(s) in the **traitImageUrls** array. If the **traitName** is `Color`, values in this field may include *Red*, *Blue*, *Green*, etc. At least one of the variations within the multiple-SKU listing must have this value.\n\n**Maximum length**: 65 characters"


class UpdateListingVisualEnhancementsInput(BaseModel):
    """This type is used to enable or disable Bold Title or Gallery Plus listing upgrades, or to add, modify, or remove a Subtitle. Each of these listing upgrades will incur a small fee."""

    bold_title: Optional[bool] = Field(alias="boldTitle", default=None)
    "This field is used to enable or disable the Bold Title listing upgrade. With this upgrade, the listing title will be in boldface type in search results for greater visibility.\n\n**Notes**:\n- If this listing upgrade is disabled for an active listing, the seller is generally not entitled to a refund against that fee.\n- This feature cannot be enabled for a motor vehicle listing as motor vehicle listing titles are automatically generated by eBay based on Year, Make, Model, and other aspects of the vehicle such as engine type and trim."
    gallery_plus: Optional[bool] = Field(alias="galleryPlus", default=None)
    "This field is used to enable or disable the Gallery Plus feature. With Gallery Plus, a larger gallery image of the item is displayed in search results.\n\n**Notes**:\n- If the this listing upgrade is disabled for an active listing, the seller is generally not entitled to a refund against that fee.\n- This feature cannot be enabled for a motor vehicle listing."
    subtitle: Optional[str] = None
    "This field is used to add or modify a customized subtitle for the listing. By using a subtitle, more keywords can be provided and search results may be improved.\n\n**Notes**:\n- If this field is included, the text in this field will overwrite the current subtitle if one is defined for the listing.\n- If the this listing upgrade is disabled for an active listing, the seller is generally not entitled to a refund against that fee.\n\n**Maximum length**: 55 characters"


class UpdateOrderTagInput(BaseModel):
    """This is the base input type for the bulkUpdateOrderTags mutation, and is used to add or delete order tags for up to 100 orders per operation."""

    action: TagUpdateAction
    "This enumerated value specifies the operation to perform on the specified tags.\n\n**Note**: Currently, `ADD` and `DELETE` are supported."
    order_id: str = Field(alias="orderId")
    "The unique identifier of the order that will have the specified tag added or deleted."
    tags: list[str]
    "This array is used to specify the order tag to add or delete for the corresponding order.\nThe only two supported values are acknowledged and unacknowledged, and only one of these values may be used per order."


class UpdatePurchaseQuoteInput(BaseModel):
    """This input is used to update an existing purchase quote when using the **bulkUpdatePurchaseQuotes** mutation."""

    email_copy_to_seller: Optional[bool] = Field(
        alias="emailCopyToSeller", default=False
    )
    "This boolean field is used to control whether or not the seller should receive an email copy of the updated purchase quote sent to the buyer. If this field is included and set to 'true', the seller will receive a copy of the updated purchase quote in their eBay Inbox.\n\n**Default value**: false"
    line_items: Optional[list["PurchaseQuoteItemInput"]] = Field(
        alias="lineItems", default=None
    )
    "This array is used to update the list of item commitments that are a part of the purchase quote. A comma is used as a delimiter for each item commitment identifier.\n\n**Note**: All item commitment IDs that are a part of the purchase quote must be included here. Omitted item commitments will be removed from the purchase quote."
    logistics_options: Optional["PurchaseQuoteLogisticsOptionInput"] = Field(
        alias="logisticsOptions", default=None
    )
    "This object is used to add or modify available shipping and/or pickup logistics options provided by the seller."
    message_to_buyer: Optional[str] = Field(alias="messageToBuyer", default=None)
    "This field allows the seller to provide a custom message to the buyer regarding the update(s) that were made to purchase quote.\n\n**Maximum length**: 512 characters"
    purchase_quote_id: str = Field(alias="purchaseQuoteId")
    "This required field is used to provide the identifier of the purchase quote to update."
    total: Optional["PurchaseQuoteTotalsInput"] = None
    "This object is used to add or modify handling charges and/or a shipping discount for a purchase quote."


class UpdateSellerReturnResponseRuleConditionInput(BaseModel):
    """This is the base request type for the **updateSellerReturnResponseRuleCondition** mutation used to create or update a single automation return rule.

    **Note**: The rule **name** is optional, but can be used to change the name of existing rule. If not provided, existing name will remain (unchanged)."""

    condition_set: "ReturnRuleConditionSetInput" = Field(alias="conditionSet")
    "This object is used to set the various conditions that an item and return request must meet to trigger the rule."
    name: Optional[str] = None
    "This optional seller-defined field can be used to set or modify the name of the rule.\n\n**Note**: If a rule name is not provided, the existing name will remain (unchanged).\n\n**Requirements:**\n- the name must be unique. No two rules can have the same name\n- the name must use characters fromteh following set: [A-Z, a-z, 0-9, hyphen(-), underscore(_), period(.), colon(:), comma(,), apostrophe(')]\n\n**Maximum length**: 100 characters"
    rule_id: str = Field(alias="ruleId")
    "The unique identifier of the return rule to be updated."


class UpdateSellerReturnResponseRulesPrioritiesInput(BaseModel):
    """This input type defines the payload for the **updateSellerReturnResponseRulesPriorities** mutation. This mutation updates the order that the seller's return response rules should be executed. To reorder the rules, provide all `ruleIds` in the list, regardless of their status (enabled or disabled). Only the priority is updated (rule status remains unchanged, disabled rules will continue to stay disabled). Once updated, the active rules are evaluated in the order specified."""

    listing_marketplace: ListingMarketplace = Field(alias="listingMarketplace")
    "The eBay marketplace where the item is **listed/published** (e.g., EBAY_US, EBAY_DE, EBAY_UK)."
    prioritized_rule_ids: list[str] = Field(alias="prioritizedRuleIds")
    "A list of one or more `ruleIds` arranged in the desired priority order. The first rule in the list represents the highest priority. All existing rules, regardless of their status (enabled or disabled), must be included in the input list or an error will be returned."


class UpdateSellerReturnRuleStatusInput(BaseModel):
    """This input type defines the payload for the **updateSellerReturnRuleStatus** mutation, which allows the seller to enable or disable a seller's rule."""

    rule_id: str = Field(alias="ruleId")
    "The unique identifier of the return rule to enable/disable."
    status: ReturnPreferenceStatus
    "The status can be `ENABLED` or `DISABLED`:\n- `ENABLED`: The rule is evaluated according to its assigned priority (lower priority number execute first). The first rule that meets the specified conditions will be applied to the return request\n- `DISABLED`: The rule is not evaluated and will be skipped"


class UpdateSellerReturnToAddressRuleConditionInput(BaseModel):
    """This input type defines the payload for the **updateSellerReturnToAddressRuleCondition** mutation, which creates or updates a single automation return rule."""

    address_route: "ReturnToAddressRouteInput" = Field(alias="addressRoute")
    "This object is used to set or modify the address routing strategy for the return-to-address rule."
    condition_set: "ReturnRuleConditionSetInput" = Field(alias="conditionSet")
    "This object is used to set the various conditions that an item and return request must meet to trigger the rule.\n\n**Note**: For an existing return-to-address rule, all specified conditions provided in each of the fields will overwrite existing conditions for the rule."
    name: Optional[str] = None
    "This optional seller-defined field can be used to set or modify the name of the rule.\n\n**Note**: If a rule name is not provided, the existing name will remain (unchanged).\n\n**Requirements:**\n- the name must be unique. No two rules can have the same name\n- the name must use characters from the following set: [A-Z, a-z, 0-9, hyphen(-), underscore(_), period(.), colon(:), comma(,), apostrophe(')]\n\n**Maximum length**: 100 characters"
    rule_id: str = Field(alias="ruleId")
    "The unique identifier of the return rule to be updated."


class UpdateSellerReturnToAddressRulesPrioritiesInput(BaseModel):
    """This input type defines the payload for the **updateSellerReturnToAddressRulesPriorities** mutation, which updates the order in which the seller's return address rules should be executed. To reorder the rules, provide all `ruleIds` in the list, regardless of their status. Only the priority is updated (rule status remains unchanged, disabled rules will continue to stay disabled). Once updated, enabled rules are evaluated in the order specified."""

    listing_marketplace: ListingMarketplace = Field(alias="listingMarketplace")
    "This enumerated value is the marketplace where the item is **listed/published** (for example, EBAY_US, EBAY_DE, EBAY_UK). All listings published on this marketplace inherit these preferences."
    prioritized_rule_ids: list[str] = Field(alias="prioritizedRuleIds")
    "A list of one or more `ruleIds` arranged in the desired priority order. The first rule in the list represents the highest priority. All existing rules, regardless of their status (enabled or disabled), must be included in the input list or an error will be returned."


class UpdateSellerRmaPreferenceInput(BaseModel):
    """This input type defines the payload for the **updateSellerRmaPreference** mutation, which when enabled, allows the seller to provide a Return Merchandise Authorization (RMA) number as part of the return shipment lifecycle."""

    listing_marketplace: ListingMarketplace = Field(alias="listingMarketplace")
    "This enumerated value is the marketplace where the item is **listed/published** (for example, `EBAY_US`, EBAY_DE`, `EBAY_UK`). All listings published on this marketplace inherit these preferences."
    rma_preference: "RmaPreferenceInput" = Field(alias="rmaPreference")
    "If enabled, an RMA is required for returns. This setting is marketplace specific."


class UpdateShippingBusinessPolicyInput(BaseModel):
    """This type is used to add or modify a shipping business policy that is to be used for the listing and/or to override the shipping costs for one or more shipping service options defined in the shipping business policy."""

    business_policy_id: str = Field(alias="businessPolicyId")
    "This field is used to add or modify a shipping business policy that will be used for the listing. The [getFulfillmentPolicies](https://developer.ebay.com/api-docs/sell/account/resources/fulfillment_policy/methods/getFulfillmentPolicies) method can be used to retrieve all shipping business policies defined for a seller on an eBay marketplace."
    override_shipping_options: Optional[
        list["UpdateListingOverrideShippingOptionInput"]
    ] = Field(alias="overrideShippingOptions", default=None)
    "This array is used to override the shipping costs for one or more shipping service options defined in the shipping business policy being used for the listing."


class UserApiRateLimitsInput(BaseModel):
    """This input type is used to filter user-level rate limit queries."""

    filters: Optional[list["ApiRateLimitsFilterInput"]] = None
    "This array provides the filters to apply when retrieving user-level API rate limits."


class UserBiddingActivityInput(BaseModel):
    """This type defines optional parameters that define a date range for which user bidding activity is being requested as well as how the returned data are organized."""

    filter_: Optional["BiddingActivityFilter"] = Field(alias="filter", default=None)
    "Optional filters used to specify:\n- The date range for which bidding activity data are returned.\n- The maximum number of items that can appear on one page of the result set.\n\nWhen This object is omitted, by default the query returns:\n- A list of items for which the user has placed a bid during the previous 90-day window.\n- The first 20 results with pagination."


class UserCustomListFilter(BaseModel):
    """This type is used to specify an array of up to 10 specific user custom Watchlists by their unique identifiers. This can be used to request only a subset of the user's custom lists, rather than retrieving all of them."""

    custom_list_ids: list[str] = Field(alias="customListIds")
    "An array of custom list identifiers specifying the user custom Watchlists to be retrieved. This array must contain at least one valid custom list ID, and each ID must correspond to a custom list owned by the authenticated user.\n\n**Maximum number of IDs**: 10 per request"


class UserCustomListsInput(BaseModel):
    """This base request type for the **userCustomLists** query is used to specify input parameters for retrieving the user's custom Watchlists."""

    filter_: Optional["UserCustomListFilter"] = Field(alias="filter", default=None)
    "This object can be used to specify up to 10 custom list to retrieve using the **userCustomLists** query. If this field is not provided, all user's custom lists will be returned in the response."


class UserFeedbackRatingSummaryInput(BaseModel):
    """This input type is used to specify the period of time used to calculate a user's overall feedback rating summary."""

    user_feedback_time_duration: UserFeedbackTimeDuration = Field(
        alias="userFeedbackTimeDuration", default=UserFeedbackTimeDuration.DAYS_30
    )
    "This enumeration value specifies the period of time for which the user's feedback metrics are calculated.\n\n**Default**: `DAYS_30`"


class UserSavedSearchesInput(BaseModel):
    """This base request type for the **userSavedSearches** query is used to specify pagination parameters for retrieving a user's saved searches.

    **Note**: All parameters are optional. If not provided, defaults will be used."""

    pagination: Optional["PageInfoInput"] = None
    "This object can be used to specify optional pagination settings that can be used to control page size and navigate through multiple pages of results. If pagination settings are not provided through this object, default pagination parameters will be applied."


class UserSavedSellersInput(BaseModel):
    """This base request type for the **userSavedSellers** query is used to specify the sort order of the response, as well as specify pagination parameters for retrieving a user's saved sellers

    **Note**: All parameters are optional. If not provided, default values will be used."""

    pagination: Optional["PageInfoInput"] = None
    "This object can be used to specify optional pagination settings that can be used to control page size and navigate through multiple pages of results. If pagination settings are not provided through this object, default pagination parameters will be applied."
    sort: UserSavedSellersSort
    "This object is used to specify the sort order for the saved sellers query results.\n\n**Note**: When a cursor is provided in pagination, the sort order from the cursor takes precedence and this sort parameter is ignored.\n\n**Default value**: `DATE_ADDED_DESC` (most recently added first)"


class UserWatchListInput(BaseModel):
    """The base request type for the **userWatchList** query. This object is used to specify pagination parameters for retrieving a user's default Watchlist.

    **Note**: All parameters are optional. If not provided, default values will be used."""

    pagination: Optional["PageInfoInput"] = None
    "This object can be used to specify optional pagination settings that can be used to control page size and navigate through multiple pages of results. If pagination settings are not provided through this object, default pagination parameters will be applied."


class VideosByIdsInput(BaseModel):
    """This input type defines the input parameters for the **videoByIds** query."""

    video_ids: list[str] = Field(alias="videoIds")
    "This array specifies the unique identifiers of the video(s) for which to retrieve video metadata."


class WatchListEntryToAdd(BaseModel):
    """This type is used to specify an item to be added to a user's Watchlist."""

    item_id: str = Field(alias="itemId")
    "The unique identifier of the item being added to a user's Watchlist."


class WatchListEntryToRemove(BaseModel):
    """This type is used to specify an item to be removed from a user's Watchlist."""

    item_id: str = Field(alias="itemId")
    "The unique identifier of an item being removed from a user's Watchlist."


AddToWatchListInput.model_rebuild()
AppendSellerReturnResponseRuleInput.model_rebuild()
AppendSellerReturnToAddressRuleInput.model_rebuild()
ApplicationApiRateLimitsInput.model_rebuild()
AttachReturnShipmentLabelInput.model_rebuild()
BiddingActivityFilter.model_rebuild()
BulkUpdateInventoryInput.model_rebuild()
BulkUpdateItemCommitmentTagsInput.model_rebuild()
BulkUpdateOrderTagsInput.model_rebuild()
BulkUpdatePurchaseQuotesInput.model_rebuild()
BuyerNegotiationHistoryInput.model_rebuild()
CommitToPurchaseInput.model_rebuild()
ContractCancellationFilterInput.model_rebuild()
ContractCancellationInitialPageInput.model_rebuild()
CounterOfferInput.model_rebuild()
CreateListingCustomPoliciesInput.model_rebuild()
CreateListingFulfillmentTermsInput.model_rebuild()
CreateListingInput.model_rebuild()
CreateListingItemCompatibilitiesInput.model_rebuild()
CreateListingItemCompatibilityInput.model_rebuild()
CreateListingItemConditionInput.model_rebuild()
CreateListingItemInput.model_rebuild()
CreateListingItemPricingTermsInput.model_rebuild()
CreateListingItemProductInput.model_rebuild()
CreateListingItemsInput.model_rebuild()
CreateListingItemTermsInput.model_rebuild()
CreateListingManufacturerInput.model_rebuild()
CreateListingPaymentTermsInput.model_rebuild()
CreateListingProductIdentifiersInput.model_rebuild()
CreateListingProductInput.model_rebuild()
CreateListingRegionalProductCompliancePoliciesInput.model_rebuild()
CreateListingRegionalTakebackPoliciesInput.model_rebuild()
CreateListingRegulatoryInput.model_rebuild()
CreateListingResponsiblePersonInput.model_rebuild()
CreateListingReturnTermsInput.model_rebuild()
CreateListingSellerContactInput.model_rebuild()
CreateListingShippingPackageSpecificationsInput.model_rebuild()
CreateListingShippingServiceInput.model_rebuild()
CreateListingShippingTermsInput.model_rebuild()
CreateListingTermsInput.model_rebuild()
CreateListingVariationImagesVaryByTraitInput.model_rebuild()
CreateListingVariationsInput.model_rebuild()
CreatePurchaseQuoteInput.model_rebuild()
CreateSecondChanceListingInput.model_rebuild()
CreateShippingBusinessPolicyInput.model_rebuild()
CustomListItemsInput.model_rebuild()
DeclineCancellationFulfillmentDetailsInput.model_rebuild()
DeclineContractCancellationInput.model_rebuild()
EndListingInput.model_rebuild()
ExternalProductDetailsInput.model_rebuild()
InquiryShipmentTrackingInput.model_rebuild()
ItemCommitmentsDateRangeInput.model_rebuild()
ItemCommitmentsFirstFilterInput.model_rebuild()
ItemCommitmentsFirstPageInput.model_rebuild()
ItemCommitmentsInput.model_rebuild()
MakeOfferInput.model_rebuild()
NegotiationHistoryFilters.model_rebuild()
OrderInquiryFilterInput.model_rebuild()
OrderInquiryInitialPageInput.model_rebuild()
OrderReturnFilterInput.model_rebuild()
OrderReturnInitialPageInput.model_rebuild()
OrdersDateRangeInput.model_rebuild()
OrdersFirstFilterInput.model_rebuild()
OrdersFirstPageInput.model_rebuild()
OrdersInput.model_rebuild()
PickupLogisticsOptionInput.model_rebuild()
ProcessReturnRefundInput.model_rebuild()
ProposeKeepItemWithPartialRefundInput.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryInput.model_rebuild()
PurchaseQuoteDateRangeInput.model_rebuild()
PurchaseQuoteFirstFilterInput.model_rebuild()
PurchaseQuoteLogisticsOptionInput.model_rebuild()
PurchaseQuotesFirstPageInput.model_rebuild()
PurchaseQuotesInput.model_rebuild()
PurchaseQuoteTotalsInput.model_rebuild()
RecordReturnLabelSentOfflineInput.model_rebuild()
RelistListingCustomPoliciesInput.model_rebuild()
RelistListingFulfillmentTermsInput.model_rebuild()
RelistListingInput.model_rebuild()
RelistListingItemCompatibilitiesInput.model_rebuild()
RelistListingItemCompatibilityInput.model_rebuild()
RelistListingItemConditionInput.model_rebuild()
RelistListingItemInput.model_rebuild()
RelistListingItemPricingTermsInput.model_rebuild()
RelistListingItemProductInput.model_rebuild()
RelistListingItemsInput.model_rebuild()
RelistListingItemTermsInput.model_rebuild()
RelistListingManufacturerInput.model_rebuild()
RelistListingPaymentTermsInput.model_rebuild()
RelistListingProductIdentifiersInput.model_rebuild()
RelistListingProductInput.model_rebuild()
RelistListingRegionalProductCompliancePoliciesInput.model_rebuild()
RelistListingRegionalTakebackPoliciesInput.model_rebuild()
RelistListingRegulatoryInput.model_rebuild()
RelistListingResponsiblePersonInput.model_rebuild()
RelistListingReturnTermsInput.model_rebuild()
RelistListingSellerContactInput.model_rebuild()
RelistListingShippingPackageSpecificationsInput.model_rebuild()
RelistListingShippingServiceInput.model_rebuild()
RelistListingShippingTermsInput.model_rebuild()
RelistListingTermsInput.model_rebuild()
RelistListingVariationImagesVaryByTraitInput.model_rebuild()
RelistListingVariationsInput.model_rebuild()
RelistShippingBusinessPolicyInput.model_rebuild()
RemoveFromWatchListInput.model_rebuild()
RequestPurchaseQuoteInput.model_rebuild()
ReturnLabelTrackingInput.model_rebuild()
ReturnRuleConditionInput.model_rebuild()
ReturnRuleConditionSetInput.model_rebuild()
ReturnShipmentLabelInput.model_rebuild()
SellerActiveListingSearchFilterInput.model_rebuild()
SellerActiveListingSearchInput.model_rebuild()
SellerContractCancellationsInput.model_rebuild()
SellerEndedListingSearchFilterInput.model_rebuild()
SellerEndedListingSearchInput.model_rebuild()
SellerListingInput.model_rebuild()
SellerListingsInput.model_rebuild()
SellerNegotiationHistoryInput.model_rebuild()
SellerOrderInquiriesInput.model_rebuild()
SellerOrderReturnsInput.model_rebuild()
SellerScheduledListingSearchFilterInput.model_rebuild()
SellerScheduledListingSearchInput.model_rebuild()
ShippingLogisticsOptionInput.model_rebuild()
StartListingPreviewsCreationInput.model_rebuild()
UpdateInventoryInput.model_rebuild()
UpdateListingCustomPoliciesInput.model_rebuild()
UpdateListingFulfillmentTermsInput.model_rebuild()
UpdateListingInput.model_rebuild()
UpdateListingItemCompatibilitiesInput.model_rebuild()
UpdateListingItemCompatibilityInput.model_rebuild()
UpdateListingItemConditionInput.model_rebuild()
UpdateListingItemInput.model_rebuild()
UpdateListingItemPricingTermsInput.model_rebuild()
UpdateListingItemProductInput.model_rebuild()
UpdateListingItemsInput.model_rebuild()
UpdateListingItemTermsInput.model_rebuild()
UpdateListingManufacturerInput.model_rebuild()
UpdateListingPaymentTermsInput.model_rebuild()
UpdateListingProductIdentifiersInput.model_rebuild()
UpdateListingProductInput.model_rebuild()
UpdateListingRegionalProductCompliancePoliciesInput.model_rebuild()
UpdateListingRegionalTakebackPoliciesInput.model_rebuild()
UpdateListingRegulatoryInput.model_rebuild()
UpdateListingResponsiblePersonInput.model_rebuild()
UpdateListingReturnTermsInput.model_rebuild()
UpdateListingSellerContactInput.model_rebuild()
UpdateListingShippingPackageSpecificationsInput.model_rebuild()
UpdateListingShippingServiceInput.model_rebuild()
UpdateListingShippingTermsInput.model_rebuild()
UpdateListingTermsInput.model_rebuild()
UpdateListingVariationImagesVaryByTraitInput.model_rebuild()
UpdateListingVariationsInput.model_rebuild()
UpdatePurchaseQuoteInput.model_rebuild()
UpdateSellerReturnResponseRuleConditionInput.model_rebuild()
UpdateSellerReturnToAddressRuleConditionInput.model_rebuild()
UpdateSellerRmaPreferenceInput.model_rebuild()
UpdateShippingBusinessPolicyInput.model_rebuild()
UserApiRateLimitsInput.model_rebuild()
UserBiddingActivityInput.model_rebuild()
UserCustomListsInput.model_rebuild()
UserSavedSearchesInput.model_rebuild()
UserSavedSellersInput.model_rebuild()
UserWatchListInput.model_rebuild()
