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

from enum import Enum


class BidStatus(str, Enum):
    OUTBID = "OUTBID"
    WINNING = "WINNING"


class BulkDataTransferThresholdsMetricType(str, Enum):
    USER = "USER"


class BusinessPolicyMarketplace(str, Enum):
    EBAY_AT = "EBAY_AT"
    EBAY_AU = "EBAY_AU"
    EBAY_BE = "EBAY_BE"
    EBAY_BEFR = "EBAY_BEFR"
    EBAY_CA = "EBAY_CA"
    EBAY_CAFR = "EBAY_CAFR"
    EBAY_CH = "EBAY_CH"
    EBAY_DE = "EBAY_DE"
    EBAY_ES = "EBAY_ES"
    EBAY_FR = "EBAY_FR"
    EBAY_GB = "EBAY_GB"
    EBAY_HK = "EBAY_HK"
    EBAY_IE = "EBAY_IE"
    EBAY_IT = "EBAY_IT"
    EBAY_MY = "EBAY_MY"
    EBAY_NL = "EBAY_NL"
    EBAY_PH = "EBAY_PH"
    EBAY_PL = "EBAY_PL"
    EBAY_SG = "EBAY_SG"
    EBAY_US = "EBAY_US"
    EBAY_US_MOTORS = "EBAY_US_MOTORS"


class CharityStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    NO_LONGER_ACTIVE = "NO_LONGER_ACTIVE"


class ContinentCode(str, Enum):
    AFRICA = "AFRICA"
    ASIA = "ASIA"
    EUROPE = "EUROPE"
    NORTH_AMERICA = "NORTH_AMERICA"
    SOUTH_AMERICA = "SOUTH_AMERICA"


class ContractCancellationSellerReasonInput(str, Enum):
    BUYER_REQUESTED = "BUYER_REQUESTED"
    OUT_OF_STOCK = "OUT_OF_STOCK"
    SHIPPING_ADDRESS_ISSUES = "SHIPPING_ADDRESS_ISSUES"
    UNPAID_CONTRACT = "UNPAID_CONTRACT"


class ContractCancellationSortField(str, Enum):
    REQUESTED_AT = "REQUESTED_AT"


class ContractCancellationStatusFilterPreset(str, Enum):
    AWAITING_ACTION_FROM_SELLER = "AWAITING_ACTION_FROM_SELLER"
    COMPLETED = "COMPLETED"
    DECLINED = "DECLINED"
    PENDING = "PENDING"


class CountryAlpha2Code(str, Enum):
    AD = "AD"
    AE = "AE"
    AF = "AF"
    AG = "AG"
    AI = "AI"
    AL = "AL"
    AM = "AM"
    AO = "AO"
    AQ = "AQ"
    AR = "AR"
    AS = "AS"
    AT = "AT"
    AU = "AU"
    AW = "AW"
    AX = "AX"
    AZ = "AZ"
    BA = "BA"
    BB = "BB"
    BD = "BD"
    BE = "BE"
    BF = "BF"
    BG = "BG"
    BH = "BH"
    BI = "BI"
    BJ = "BJ"
    BL = "BL"
    BM = "BM"
    BN = "BN"
    BO = "BO"
    BQ = "BQ"
    BR = "BR"
    BS = "BS"
    BT = "BT"
    BV = "BV"
    BW = "BW"
    BY = "BY"
    BZ = "BZ"
    CA = "CA"
    CC = "CC"
    CD = "CD"
    CF = "CF"
    CG = "CG"
    CH = "CH"
    CI = "CI"
    CK = "CK"
    CL = "CL"
    CM = "CM"
    CN = "CN"
    CO = "CO"
    CR = "CR"
    CV = "CV"
    CW = "CW"
    CX = "CX"
    CY = "CY"
    CZ = "CZ"
    DE = "DE"
    DJ = "DJ"
    DK = "DK"
    DM = "DM"
    DO = "DO"
    DZ = "DZ"
    EC = "EC"
    EE = "EE"
    EG = "EG"
    EH = "EH"
    ER = "ER"
    ES = "ES"
    ET = "ET"
    FI = "FI"
    FJ = "FJ"
    FK = "FK"
    FM = "FM"
    FO = "FO"
    FR = "FR"
    GA = "GA"
    GB = "GB"
    GD = "GD"
    GE = "GE"
    GF = "GF"
    GG = "GG"
    GH = "GH"
    GI = "GI"
    GL = "GL"
    GM = "GM"
    GN = "GN"
    GP = "GP"
    GQ = "GQ"
    GR = "GR"
    GS = "GS"
    GT = "GT"
    GU = "GU"
    GW = "GW"
    GY = "GY"
    HK = "HK"
    HM = "HM"
    HN = "HN"
    HR = "HR"
    HT = "HT"
    HU = "HU"
    ID = "ID"
    IE = "IE"
    IL = "IL"
    IM = "IM"
    IN = "IN"
    IO = "IO"
    IQ = "IQ"
    IS = "IS"
    IT = "IT"
    JE = "JE"
    JM = "JM"
    JO = "JO"
    JP = "JP"
    KE = "KE"
    KG = "KG"
    KH = "KH"
    KI = "KI"
    KM = "KM"
    KN = "KN"
    KR = "KR"
    KW = "KW"
    KY = "KY"
    KZ = "KZ"
    LA = "LA"
    LB = "LB"
    LC = "LC"
    LI = "LI"
    LK = "LK"
    LR = "LR"
    LS = "LS"
    LT = "LT"
    LU = "LU"
    LV = "LV"
    LY = "LY"
    MA = "MA"
    MC = "MC"
    MD = "MD"
    ME = "ME"
    MF = "MF"
    MG = "MG"
    MH = "MH"
    MK = "MK"
    ML = "ML"
    MM = "MM"
    MN = "MN"
    MO = "MO"
    MP = "MP"
    MQ = "MQ"
    MR = "MR"
    MS = "MS"
    MT = "MT"
    MU = "MU"
    MV = "MV"
    MW = "MW"
    MX = "MX"
    MY = "MY"
    MZ = "MZ"
    NA = "NA"
    NC = "NC"
    NE = "NE"
    NF = "NF"
    NG = "NG"
    NI = "NI"
    NL = "NL"
    NO = "NO"
    NP = "NP"
    NR = "NR"
    NU = "NU"
    NZ = "NZ"
    OM = "OM"
    PA = "PA"
    PE = "PE"
    PF = "PF"
    PG = "PG"
    PH = "PH"
    PK = "PK"
    PL = "PL"
    PM = "PM"
    PN = "PN"
    PR = "PR"
    PS = "PS"
    PT = "PT"
    PW = "PW"
    PY = "PY"
    QA = "QA"
    RE = "RE"
    RO = "RO"
    RS = "RS"
    RU = "RU"
    RW = "RW"
    SA = "SA"
    SB = "SB"
    SC = "SC"
    SE = "SE"
    SG = "SG"
    SH = "SH"
    SI = "SI"
    SJ = "SJ"
    SK = "SK"
    SL = "SL"
    SM = "SM"
    SN = "SN"
    SO = "SO"
    SR = "SR"
    ST = "ST"
    SV = "SV"
    SX = "SX"
    SZ = "SZ"
    TC = "TC"
    TD = "TD"
    TF = "TF"
    TG = "TG"
    TH = "TH"
    TJ = "TJ"
    TK = "TK"
    TL = "TL"
    TM = "TM"
    TN = "TN"
    TO = "TO"
    TR = "TR"
    TT = "TT"
    TV = "TV"
    TW = "TW"
    TZ = "TZ"
    UA = "UA"
    UG = "UG"
    UM = "UM"
    US = "US"
    UY = "UY"
    UZ = "UZ"
    VA = "VA"
    VC = "VC"
    VE = "VE"
    VG = "VG"
    VI = "VI"
    VN = "VN"
    VU = "VU"
    WF = "WF"
    WS = "WS"
    YE = "YE"
    YT = "YT"
    ZA = "ZA"
    ZM = "ZM"
    ZW = "ZW"


class CrossBorderTradingRegion(str, Enum):
    NORTH_AMERICA = "NORTH_AMERICA"
    UNITED_KINGDOM = "UNITED_KINGDOM"


class CurrencyAlpha3Code(str, Enum):
    AED = "AED"
    AFN = "AFN"
    ALL = "ALL"
    AMD = "AMD"
    AOA = "AOA"
    ARS = "ARS"
    AUD = "AUD"
    AWG = "AWG"
    AZN = "AZN"
    BAM = "BAM"
    BBD = "BBD"
    BDT = "BDT"
    BGN = "BGN"
    BHD = "BHD"
    BIF = "BIF"
    BMD = "BMD"
    BND = "BND"
    BOB = "BOB"
    BRL = "BRL"
    BSD = "BSD"
    BTN = "BTN"
    BWP = "BWP"
    BYN = "BYN"
    BZD = "BZD"
    CAD = "CAD"
    CDF = "CDF"
    CHF = "CHF"
    CLP = "CLP"
    CNY = "CNY"
    COP = "COP"
    CRC = "CRC"
    CUP = "CUP"
    CVE = "CVE"
    CZK = "CZK"
    DJF = "DJF"
    DKK = "DKK"
    DOP = "DOP"
    DZD = "DZD"
    EGP = "EGP"
    ERN = "ERN"
    ETB = "ETB"
    EUR = "EUR"
    FJD = "FJD"
    FKP = "FKP"
    GBP = "GBP"
    GEL = "GEL"
    GHS = "GHS"
    GIP = "GIP"
    GMD = "GMD"
    GNF = "GNF"
    GTQ = "GTQ"
    GYD = "GYD"
    HKD = "HKD"
    HNL = "HNL"
    HTG = "HTG"
    HUF = "HUF"
    IDR = "IDR"
    ILS = "ILS"
    INR = "INR"
    IQD = "IQD"
    IRR = "IRR"
    ISK = "ISK"
    JMD = "JMD"
    JOD = "JOD"
    JPY = "JPY"
    KES = "KES"
    KGS = "KGS"
    KHR = "KHR"
    KMF = "KMF"
    KRW = "KRW"
    KWD = "KWD"
    KYD = "KYD"
    KZT = "KZT"
    LAK = "LAK"
    LBP = "LBP"
    LKR = "LKR"
    LRD = "LRD"
    LSL = "LSL"
    LYD = "LYD"
    MAD = "MAD"
    MDL = "MDL"
    MGA = "MGA"
    MKD = "MKD"
    MMK = "MMK"
    MNT = "MNT"
    MOP = "MOP"
    MRU = "MRU"
    MUR = "MUR"
    MVR = "MVR"
    MWK = "MWK"
    MXN = "MXN"
    MYR = "MYR"
    MZN = "MZN"
    NAD = "NAD"
    NGN = "NGN"
    NIO = "NIO"
    NOK = "NOK"
    NPR = "NPR"
    NZD = "NZD"
    OMR = "OMR"
    PAB = "PAB"
    PEN = "PEN"
    PGK = "PGK"
    PHP = "PHP"
    PKR = "PKR"
    PLN = "PLN"
    PYG = "PYG"
    QAR = "QAR"
    RON = "RON"
    RSD = "RSD"
    RUB = "RUB"
    RWF = "RWF"
    SAR = "SAR"
    SBD = "SBD"
    SCR = "SCR"
    SDG = "SDG"
    SEK = "SEK"
    SGD = "SGD"
    SHP = "SHP"
    SLE = "SLE"
    SOS = "SOS"
    SRD = "SRD"
    SSP = "SSP"
    STN = "STN"
    SYP = "SYP"
    SZL = "SZL"
    THB = "THB"
    TJS = "TJS"
    TMT = "TMT"
    TND = "TND"
    TOP = "TOP"
    TRY = "TRY"
    TTD = "TTD"
    TWD = "TWD"
    TZS = "TZS"
    UAH = "UAH"
    UGX = "UGX"
    USD = "USD"
    UYU = "UYU"
    UZS = "UZS"
    VES = "VES"
    VND = "VND"
    VUV = "VUV"
    WST = "WST"
    XAF = "XAF"
    XCD = "XCD"
    XOF = "XOF"
    XPF = "XPF"
    YER = "YER"
    ZAR = "ZAR"
    ZMW = "ZMW"


class CustomListFailureReason(str, Enum):
    CUSTOM_LIST_NOT_FOUND = "CUSTOM_LIST_NOT_FOUND"


class DimensionUnitType(str, Enum):
    CENTIMETER = "CENTIMETER"
    FEET = "FEET"
    INCH = "INCH"
    METER = "METER"


class DistanceUnit(str, Enum):
    MILES = "MILES"


class EndListingReason(str, Enum):
    END_AUCTION_AND_SELL = "END_AUCTION_AND_SELL"
    END_ITEM_ON_ZERO_QUANTITY = "END_ITEM_ON_ZERO_QUANTITY"
    ERROR_IN_LISTING = "ERROR_IN_LISTING"
    ERROR_IN_PRICE = "ERROR_IN_PRICE"
    LOST = "LOST"
    NOT_AVAILABLE = "NOT_AVAILABLE"
    SOLD_VEHICLE = "SOLD_VEHICLE"


class ExchangeAmountScenario(str, Enum):
    BUYER_CURRENCY = "BUYER_CURRENCY"
    SELLER_CURRENCY = "SELLER_CURRENCY"


class ExternalProductIdentifierEnum(str, Enum):
    EAN = "EAN"
    ISBN = "ISBN"
    MPN = "MPN"
    UPC = "UPC"


class FilenameExtension(str, Enum):
    DOC = "DOC"
    DOCX = "DOCX"
    GIF = "GIF"
    JPG = "JPG"
    PDF = "PDF"


class ItemCommitmentsDateType(str, Enum):
    CREATED = "CREATED"
    UPDATED = "UPDATED"


class ItemCommitmentsSortField(str, Enum):
    CREATED_AT = "CREATED_AT"
    UPDATED_AT = "UPDATED_AT"


class ListingDaysCode(str, Enum):
    EVERYDAY = "EVERYDAY"
    WEEKDAYS = "WEEKDAYS"
    WEEKENDS = "WEEKENDS"


class ListingDurationInDays(str, Enum):
    DAYS_1 = "DAYS_1"
    DAYS_10 = "DAYS_10"
    DAYS_120 = "DAYS_120"
    DAYS_14 = "DAYS_14"
    DAYS_21 = "DAYS_21"
    DAYS_3 = "DAYS_3"
    DAYS_30 = "DAYS_30"
    DAYS_5 = "DAYS_5"
    DAYS_60 = "DAYS_60"
    DAYS_7 = "DAYS_7"
    DAYS_90 = "DAYS_90"
    GTC = "GTC"


class ListingFeeDiscount(str, Enum):
    PROMOTION = "PROMOTION"
    SPECIAL_OFFER = "SPECIAL_OFFER"


class ListingFeeType(str, Enum):
    BOLD = "BOLD"
    BUYITNOW = "BUYITNOW"
    DESIGNER = "DESIGNER"
    EXTENDED_DURATION_LISTING = "EXTENDED_DURATION_LISTING"
    GALLERY = "GALLERY"
    GALLERY_PLUS = "GALLERY_PLUS"
    INSERTION = "INSERTION"
    INTERNATIONAL_LISTING = "INTERNATIONAL_LISTING"
    PHOTO_COUNT = "PHOTO_COUNT"
    PRIVATE_LISTING = "PRIVATE_LISTING"
    RESERVE = "RESERVE"
    SCHEDULED = "SCHEDULED"
    SUBTITLE = "SUBTITLE"


class ListingFormatType(str, Enum):
    AUCTION = "AUCTION"
    CLASSIFIED_AD = "CLASSIFIED_AD"
    FIXED_PRICE = "FIXED_PRICE"


class ListingMarketplace(str, Enum):
    EBAY_AT = "EBAY_AT"
    EBAY_AU = "EBAY_AU"
    EBAY_BE = "EBAY_BE"
    EBAY_BEFR = "EBAY_BEFR"
    EBAY_BENL = "EBAY_BENL"
    EBAY_CA = "EBAY_CA"
    EBAY_CAFR = "EBAY_CAFR"
    EBAY_CH = "EBAY_CH"
    EBAY_DE = "EBAY_DE"
    EBAY_ES = "EBAY_ES"
    EBAY_FR = "EBAY_FR"
    EBAY_GB = "EBAY_GB"
    EBAY_HK = "EBAY_HK"
    EBAY_IE = "EBAY_IE"
    EBAY_IT = "EBAY_IT"
    EBAY_MOTORS_US = "EBAY_MOTORS_US"
    EBAY_MY = "EBAY_MY"
    EBAY_NL = "EBAY_NL"
    EBAY_PH = "EBAY_PH"
    EBAY_PL = "EBAY_PL"
    EBAY_SG = "EBAY_SG"
    EBAY_US = "EBAY_US"


class ListingMinimumAdvertisedPriceExposure(str, Enum):
    DURING_CHECKOUT = "DURING_CHECKOUT"
    PRE_CHECKOUT = "PRE_CHECKOUT"


class ListingPackageType(str, Enum):
    BULKY_GOODS = "BULKY_GOODS"
    CARAVAN = "CARAVAN"
    CARS = "CARS"
    EURO_PALLET = "EURO_PALLET"
    EXPANDABLE_TOUGH_BAGS = "EXPANDABLE_TOUGH_BAGS"
    EXTRA_LARGE_PACK = "EXTRA_LARGE_PACK"
    FURNITURE = "FURNITURE"
    INDUSTRY_VEHICLES = "INDUSTRY_VEHICLES"
    LARGE_CANADA_POST_BOX = "LARGE_CANADA_POST_BOX"
    LARGE_CANADA_POST_BUBBLE_MAILER = "LARGE_CANADA_POST_BUBBLE_MAILER"
    LARGE_ENVELOPE = "LARGE_ENVELOPE"
    LETTER = "LETTER"
    MAILING_BOXES = "MAILING_BOXES"
    MEDIUM_CANADA_POST_BOX = "MEDIUM_CANADA_POST_BOX"
    MEDIUM_CANADA_POST_BUBBLE_MAILER = "MEDIUM_CANADA_POST_BUBBLE_MAILER"
    MOTORBIKES = "MOTORBIKES"
    NONE = "NONE"
    ONE_WAY_PALLET = "ONE_WAY_PALLET"
    PACKAGE_THICK_ENVELOPE = "PACKAGE_THICK_ENVELOPE"
    PADDED_BAGS = "PADDED_BAGS"
    PARCEL_OR_PADDED_ENVELOPE = "PARCEL_OR_PADDED_ENVELOPE"
    ROLL = "ROLL"
    SMALL_CANADA_POST_BOX = "SMALL_CANADA_POST_BOX"
    SMALL_CANADA_POST_BUBBLE_MAILER = "SMALL_CANADA_POST_BUBBLE_MAILER"
    TOUGH_BAGS = "TOUGH_BAGS"
    UPS_LETTER = "UPS_LETTER"
    USPS_FLAT_RATE_ENVELOPE = "USPS_FLAT_RATE_ENVELOPE"
    USPS_LARGE_PACK = "USPS_LARGE_PACK"
    VERY_LARGE_PACK = "VERY_LARGE_PACK"
    WINE_PAK = "WINE_PAK"


class ListingPaymentMethod(str, Enum):
    CASH_ON_DELIVERY = "CASH_ON_DELIVERY"
    CASH_ON_PICKUP = "CASH_ON_PICKUP"
    MONEY_ORDER_CASHIERS_CHECK = "MONEY_ORDER_CASHIERS_CHECK"
    PAYMENT_SEE_DESCRIPTION = "PAYMENT_SEE_DESCRIPTION"
    PERSONAL_CHECK = "PERSONAL_CHECK"


class ListingPreviewProductAspectValueConfidenceEnum(str, Enum):
    HINT = "HINT"
    PREFILL = "PREFILL"


class ListingPreviewsCreationTaskCompletionStatus(str, Enum):
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_ERROR = "COMPLETED_WITH_ERROR"
    FAILED = "FAILED"


class ListingRefundMethod(str, Enum):
    MONEY_BACK = "MONEY_BACK"
    MONEY_BACK_OR_REPLACEMENT = "MONEY_BACK_OR_REPLACEMENT"


class ListingShippingCostType(str, Enum):
    CALCULATED = "CALCULATED"
    FLAT = "FLAT"
    FREIGHT = "FREIGHT"
    NOT_SPECIFIED = "NOT_SPECIFIED"


class ListingShippingType(str, Enum):
    CALCULATED = "CALCULATED"
    FLAT = "FLAT"
    FREIGHT = "FREIGHT"
    NOT_SPECIFIED = "NOT_SPECIFIED"


class ListingStatusEnum(str, Enum):
    ACTIVE = "ACTIVE"
    ENDED = "ENDED"
    SCHEDULED = "SCHEDULED"


class ListingTimeDuration(str, Enum):
    DAYS_0 = "DAYS_0"
    DAYS_1 = "DAYS_1"
    DAYS_10 = "DAYS_10"
    DAYS_14 = "DAYS_14"
    DAYS_15 = "DAYS_15"
    DAYS_2 = "DAYS_2"
    DAYS_20 = "DAYS_20"
    DAYS_25 = "DAYS_25"
    DAYS_3 = "DAYS_3"
    DAYS_30 = "DAYS_30"
    DAYS_4 = "DAYS_4"
    DAYS_40 = "DAYS_40"
    DAYS_5 = "DAYS_5"
    DAYS_6 = "DAYS_6"
    DAYS_60 = "DAYS_60"
    DAYS_7 = "DAYS_7"
    MONTHS_1 = "MONTHS_1"
    NOT_SPECIFIED = "NOT_SPECIFIED"


class LogisticsOptionType(str, Enum):
    CALCULATED = "CALCULATED"
    FLAT = "FLAT"
    FREIGHT = "FREIGHT"
    NOT_SPECIFIED = "NOT_SPECIFIED"


class Marketplace(str, Enum):
    EBAY_AT = "EBAY_AT"
    EBAY_AU = "EBAY_AU"
    EBAY_BEFR = "EBAY_BEFR"
    EBAY_BENL = "EBAY_BENL"
    EBAY_CA = "EBAY_CA"
    EBAY_CAFR = "EBAY_CAFR"
    EBAY_CH = "EBAY_CH"
    EBAY_DE = "EBAY_DE"
    EBAY_ES = "EBAY_ES"
    EBAY_FR = "EBAY_FR"
    EBAY_GB = "EBAY_GB"
    EBAY_HK = "EBAY_HK"
    EBAY_IE = "EBAY_IE"
    EBAY_IT = "EBAY_IT"
    EBAY_MY = "EBAY_MY"
    EBAY_NL = "EBAY_NL"
    EBAY_PH = "EBAY_PH"
    EBAY_PL = "EBAY_PL"
    EBAY_SG = "EBAY_SG"
    EBAY_US = "EBAY_US"
    EBAY_US_MOTORS = "EBAY_US_MOTORS"


class MeasurementSystem(str, Enum):
    ENGLISH = "ENGLISH"
    METRIC = "METRIC"


class NegotiationCreatorRoleFilter(str, Enum):
    ALL = "ALL"
    BUYER = "BUYER"
    SELLER = "SELLER"


class NegotiationParticipantRole(str, Enum):
    BUYER = "BUYER"
    SELLER = "SELLER"


class NegotiationStatusFilter(str, Enum):
    ACCEPTED = "ACCEPTED"
    ACTIONABLE = "ACTIONABLE"
    ALL = "ALL"
    COMPLETED = "COMPLETED"
    DECLINED = "DECLINED"
    EXPIRED = "EXPIRED"
    PENDING = "PENDING"


class OfferStatus(str, Enum):
    ACCEPTED = "ACCEPTED"
    ADMIN_ENDED = "ADMIN_ENDED"
    AUTO_ACCEPTED = "AUTO_ACCEPTED"
    AUTO_DECLINED = "AUTO_DECLINED"
    CANCELED = "CANCELED"
    COUNTERED = "COUNTERED"
    DECLINED = "DECLINED"
    EXPIRED = "EXPIRED"
    PAYMENT_PENDING = "PAYMENT_PENDING"
    PENDING = "PENDING"
    RETRACTED = "RETRACTED"
    SELLER_ACCEPTED = "SELLER_ACCEPTED"


class OfflineReturnLabelChannelInput(str, Enum):
    COMMUNICATED_TO_BUYER = "COMMUNICATED_TO_BUYER"
    RETURN_LABEL_IN_THE_BOX = "RETURN_LABEL_IN_THE_BOX"


class OperationMode(str, Enum):
    EXECUTE = "EXECUTE"
    VALIDATE = "VALIDATE"


class OrderInquiryFilterPreset(str, Enum):
    AWAITING_ACTION_FROM_EBAY = "AWAITING_ACTION_FROM_EBAY"
    AWAITING_ACTION_FROM_SELLER = "AWAITING_ACTION_FROM_SELLER"
    CLOSED = "CLOSED"


class OrderInquirySortField(str, Enum):
    CREATED_AT = "CREATED_AT"


class OrderReturnFilterPreset(str, Enum):
    AWAITING_ACTION_FROM_BUYER = "AWAITING_ACTION_FROM_BUYER"
    AWAITING_ACTION_FROM_EBAY = "AWAITING_ACTION_FROM_EBAY"
    AWAITING_ACTION_FROM_SELLER = "AWAITING_ACTION_FROM_SELLER"
    CLOSED = "CLOSED"
    IN_PROGRESS = "IN_PROGRESS"


class OrderReturnSortField(str, Enum):
    REQUESTED_AT = "REQUESTED_AT"


class OrdersDateType(str, Enum):
    CONFIRMED = "CONFIRMED"
    UPDATED = "UPDATED"


class OrdersSortField(str, Enum):
    CONFIRMED_AT = "CONFIRMED_AT"
    UPDATED_AT = "UPDATED_AT"


class PaymentMethods(str, Enum):
    CASH_IN_PERSON = "CASH_IN_PERSON"
    CASH_ON_PICKUP = "CASH_ON_PICKUP"
    MONEY_ORDER = "MONEY_ORDER"
    PERSONAL_CHECK = "PERSONAL_CHECK"


class PaymentState(str, Enum):
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    FAILURE = "FAILURE"
    IN_PROGRESS = "IN_PROGRESS"
    NOT_STARTED = "NOT_STARTED"


class PolicyFramework(str, Enum):
    BULK_DATA_TRANSFER_POLICY = "BULK_DATA_TRANSFER_POLICY"


class PostPurchaseActorRole(str, Enum):
    BUYER = "BUYER"
    EBAY = "EBAY"
    SELLER = "SELLER"


class PostPurchaseCaseDecisionFavor(str, Enum):
    BOTH = "BOTH"
    BUYER = "BUYER"
    NONE = "NONE"
    SELLER = "SELLER"


class PurchaseQuoteDateType(str, Enum):
    CREATED = "CREATED"
    UPDATED = "UPDATED"


class PurchaseQuoteSortField(str, Enum):
    CREATED_AT = "CREATED_AT"
    UPDATED_AT = "UPDATED_AT"


class RateLimitTargetFilterStatus(str, Enum):
    EXACT = "EXACT"
    NO_MATCH = "NO_MATCH"
    PARTIAL = "PARTIAL"
    UNFILTERED = "UNFILTERED"


class RefundType(str, Enum):
    MONEY_BACK = "MONEY_BACK"
    MONEY_BACK_OR_REPLACEMENT = "MONEY_BACK_OR_REPLACEMENT"


class ReturnLabelProvisionOption(str, Enum):
    ATTACH_LABEL_TO_RETURN = "ATTACH_LABEL_TO_RETURN"
    RECORD_LABEL_SENT_OFFLINE = "RECORD_LABEL_SENT_OFFLINE"
    USE_PLATFORM_LABEL = "USE_PLATFORM_LABEL"


class ReturnPreferenceStatus(str, Enum):
    DISABLED = "DISABLED"
    ENABLED = "ENABLED"


class ReturnReasonInput(str, Enum):
    ARRIVED_LATE = "ARRIVED_LATE"
    COUNTERFEIT = "COUNTERFEIT"
    DAMAGED_ITEM_RECEIVED = "DAMAGED_ITEM_RECEIVED"
    DEFECTIVE = "DEFECTIVE"
    DID_NOT_LIKE_ITEM = "DID_NOT_LIKE_ITEM"
    FIT_COMPATIBILITY_ISSUE = "FIT_COMPATIBILITY_ISSUE"
    FOUND_BETTER_PRICE = "FOUND_BETTER_PRICE"
    MISSING_PARTS = "MISSING_PARTS"
    NOT_AS_DESCRIBED = "NOT_AS_DESCRIBED"
    NO_LONGER_NEED_ITEM = "NO_LONGER_NEED_ITEM"
    ORDERED_ACCIDENTALLY = "ORDERED_ACCIDENTALLY"
    ORDERED_WRONG_SIZE = "ORDERED_WRONG_SIZE"
    UNDISCLOSED = "UNDISCLOSED"
    WITHDRAW_FROM_PURCHASE_CONTRACT = "WITHDRAW_FROM_PURCHASE_CONTRACT"
    WRONG_ITEM_RECEIVED = "WRONG_ITEM_RECEIVED"


class ReturnResponseStrategyInput(str, Enum):
    APPROVE_KEEP_THE_ITEM = "APPROVE_KEEP_THE_ITEM"
    APPROVE_RETURN_THE_ITEM = "APPROVE_RETURN_THE_ITEM"


class ReturnRuleDisabler(str, Enum):
    SELLER = "SELLER"
    SYSTEM = "SYSTEM"


class ReturnRuleLogicalOperator(str, Enum):
    AND = "AND"


class ReturnToAddressRoutingStrategyInput(str, Enum):
    RETURN_TO_ADDRESS_CLOSEST_TO_BUYER = "RETURN_TO_ADDRESS_CLOSEST_TO_BUYER"
    RETURN_TO_ORIGINAL_SHIP_FROM_ADDRESS = "RETURN_TO_ORIGINAL_SHIP_FROM_ADDRESS"
    RETURN_TO_SPECIFIC_ADDRESS = "RETURN_TO_SPECIFIC_ADDRESS"


class SavedSearchRequestParamBuyingFormat(str, Enum):
    ALL_ITEMS = "ALL_ITEMS"
    AUCTION_ITEMS_ONLY = "AUCTION_ITEMS_ONLY"
    CLASSIFIED_ITEMS_ONLY = "CLASSIFIED_ITEMS_ONLY"
    FIXED_PRICE_ITEM = "FIXED_PRICE_ITEM"


class SavedSearchRequestParamSearchFlag(str, Enum):
    CHARITY = "CHARITY"
    FREE_SHIPPING = "FREE_SHIPPING"
    LOCAL_SEARCH = "LOCAL_SEARCH"
    LOT = "LOT"


class SavedSearchRequestParamSortOption(str, Enum):
    BEST_MATCH = "BEST_MATCH"
    DISTANCE = "DISTANCE"
    END_TIME = "END_TIME"
    PRICE_PLUS_SHIPPING_HIGHEST = "PRICE_PLUS_SHIPPING_HIGHEST"
    PRICE_PLUS_SHIPPING_LOWEST = "PRICE_PLUS_SHIPPING_LOWEST"
    START_DATE = "START_DATE"


class SecondChanceListingDurationInDays(str, Enum):
    DAYS_1 = "DAYS_1"
    DAYS_3 = "DAYS_3"
    DAYS_5 = "DAYS_5"
    DAYS_7 = "DAYS_7"


class SellerListingSortFieldEnum(str, Enum):
    AVAILABLE_QUANTITY = "AVAILABLE_QUANTITY"
    BID_COUNT = "BID_COUNT"
    CURRENT_PRICE = "CURRENT_PRICE"
    CUSTOM_LABEL_SKU = "CUSTOM_LABEL_SKU"
    DURATION = "DURATION"
    END_TIME = "END_TIME"
    FORMAT = "FORMAT"
    LISTED_QUANTITY = "LISTED_QUANTITY"
    LISTING_ID = "LISTING_ID"
    RESERVE_PRICE = "RESERVE_PRICE"
    SHIPPING_COST = "SHIPPING_COST"
    SOLD_QUANTITY = "SOLD_QUANTITY"
    START_PRICE = "START_PRICE"
    START_TIME = "START_TIME"
    TIME_LEFT = "TIME_LEFT"
    TITLE = "TITLE"
    WATCH_COUNT = "WATCH_COUNT"


class SellerShippingRegionCode(str, Enum):
    ADELAIDE_METRO = "ADELAIDE_METRO"
    ALASKA_HAWAII = "ALASKA_HAWAII"
    AMERICAS = "AMERICAS"
    APO_FPO = "APO_FPO"
    BRISBANE_METRO = "BRISBANE_METRO"
    CENTRAL_AMERICA_AND_CARIBBEAN = "CENTRAL_AMERICA_AND_CARIBBEAN"
    CHANNEL_ISLANDS = "CHANNEL_ISLANDS"
    EUROPEAN_UNION = "EUROPEAN_UNION"
    GREATER_CHINA = "GREATER_CHINA"
    HIDDENSEE = "HIDDENSEE"
    ISLE_OF_WIGHT = "ISLE_OF_WIGHT"
    MELBOURNE_METRO = "MELBOURNE_METRO"
    MIDDLE_EAST = "MIDDLE_EAST"
    NONE = "NONE"
    NORDFRIESISCHE_INSELN = "NORDFRIESISCHE_INSELN"
    NORTHERN_IRELAND = "NORTHERN_IRELAND"
    NORTHERN_TERRITORY = "NORTHERN_TERRITORY"
    NSW_REGIONAL = "NSW_REGIONAL"
    OCEANIA = "OCEANIA"
    OSTFRIESISCHE_INSELN = "OSTFRIESISCHE_INSELN"
    PACK_STATION = "PACK_STATION"
    PERTH_METRO = "PERTH_METRO"
    PO_BOX = "PO_BOX"
    QLD_FAR_NORTH = "QLD_FAR_NORTH"
    QLD_REGIONAL = "QLD_REGIONAL"
    QLD_SOUTH_EAST = "QLD_SOUTH_EAST"
    REST_OF_ASIA = "REST_OF_ASIA"
    SA_REGIONAL = "SA_REGIONAL"
    SCILLY_ISLES = "SCILLY_ISLES"
    SCOTTISH_HIGHLANDS = "SCOTTISH_HIGHLANDS"
    SCOTTISH_ISLANDS = "SCOTTISH_ISLANDS"
    SOUTHEAST_ASIA = "SOUTHEAST_ASIA"
    SYDNEY_METRO = "SYDNEY_METRO"
    TASMANIA = "TASMANIA"
    US_PROTECTORATES = "US_PROTECTORATES"
    VIC_REGIONAL = "VIC_REGIONAL"
    WA_REGIONAL = "WA_REGIONAL"
    WA_REMOTE = "WA_REMOTE"
    WORLDWIDE = "WORLDWIDE"


class SellerSubscriptionPlanType(str, Enum):
    EBAY_STORE_ANCHOR = "EBAY_STORE_ANCHOR"
    EBAY_STORE_BASIC = "EBAY_STORE_BASIC"
    EBAY_STORE_ENTERPRISE = "EBAY_STORE_ENTERPRISE"
    EBAY_STORE_FEATURED = "EBAY_STORE_FEATURED"
    EBAY_STORE_STARTER = "EBAY_STORE_STARTER"


class SellerSupportListingDaysCode(str, Enum):
    EVERYDAY = "EVERYDAY"
    WEEKDAYS = "WEEKDAYS"
    WEEKENDS = "WEEKENDS"


class SortOrder(str, Enum):
    ASC = "ASC"
    DESC = "DESC"


class TagUpdateAction(str, Enum):
    ADD = "ADD"
    DELETE = "DELETE"


class ThresholdStatus(str, Enum):
    NORMAL = "NORMAL"
    REACHED = "REACHED"
    WARNING = "WARNING"


class UserBenefitMembershipType(str, Enum):
    EBAY_PLUS = "EBAY_PLUS"


class UserFeedbackTimeDuration(str, Enum):
    DAYS_180 = "DAYS_180"
    DAYS_30 = "DAYS_30"
    DAYS_365 = "DAYS_365"
    DAYS_7 = "DAYS_7"
    DAYS_90 = "DAYS_90"
    LIFETIME = "LIFETIME"


class UserRegistrationMarketplace(str, Enum):
    EBAY_AT = "EBAY_AT"
    EBAY_AU = "EBAY_AU"
    EBAY_BE = "EBAY_BE"
    EBAY_BENL = "EBAY_BENL"
    EBAY_CA = "EBAY_CA"
    EBAY_CH = "EBAY_CH"
    EBAY_DE = "EBAY_DE"
    EBAY_ES = "EBAY_ES"
    EBAY_FR = "EBAY_FR"
    EBAY_GB = "EBAY_GB"
    EBAY_HK = "EBAY_HK"
    EBAY_IE = "EBAY_IE"
    EBAY_IT = "EBAY_IT"
    EBAY_MY = "EBAY_MY"
    EBAY_NL = "EBAY_NL"
    EBAY_PH = "EBAY_PH"
    EBAY_PL = "EBAY_PL"
    EBAY_SG = "EBAY_SG"
    EBAY_TW = "EBAY_TW"
    EBAY_US = "EBAY_US"


class UserSavedSellersSort(str, Enum):
    DATE_ADDED_DESC = "DATE_ADDED_DESC"
    SELLER_NAME_ASC = "SELLER_NAME_ASC"


class VideoPlaylistProtocolEnum(str, Enum):
    DASH = "DASH"
    HLS = "HLS"


class VideoProcessingFailureCategoryEnum(str, Enum):
    INTERNAL = "INTERNAL"
    REQUEST = "REQUEST"


class VideoRejectReasonEnum(str, Enum):
    BLURRED = "BLURRED"
    DIRECTS_OFF_EBAY = "DIRECTS_OFF_EBAY"
    DISTORTED_AUDIO = "DISTORTED_AUDIO"
    FREEZES = "FREEZES"
    INAPPROPRIATE_DEPICTION = "INAPPROPRIATE_DEPICTION"
    MAX_LENGTH_EXCEEDED = "MAX_LENGTH_EXCEEDED"
    NUDITY = "NUDITY"
    OFFENSIVE_CONTENT = "OFFENSIVE_CONTENT"
    OTHER_POLICY_VIOLATION = "OTHER_POLICY_VIOLATION"
    PIXELATED = "PIXELATED"


class VideoStatusEnum(str, Enum):
    BLOCKED = "BLOCKED"
    LIVE = "LIVE"
    PENDING_UPLOAD = "PENDING_UPLOAD"
    PROCESSING = "PROCESSING"
    PROCESSING_FAILED = "PROCESSING_FAILED"


class WatchListAddFailureReason(str, Enum):
    ITEM_ALREADY_WATCHED = "ITEM_ALREADY_WATCHED"
    ITEM_NOT_ACTIVE = "ITEM_NOT_ACTIVE"
    ITEM_NOT_FOUND = "ITEM_NOT_FOUND"
    WATCHLIST_FULL = "WATCHLIST_FULL"


class WatchListRemoveFailureReason(str, Enum):
    ITEM_NOT_WATCHED = "ITEM_NOT_WATCHED"


class WeightUnitType(str, Enum):
    GRAM = "GRAM"
    KILOGRAM = "KILOGRAM"
    OUNCE = "OUNCE"
    POUND = "POUND"


class WithholdReturnRefundReasonInput(str, Enum):
    RETURNED_IN_DAMAGED_CONDITION = "RETURNED_IN_DAMAGED_CONDITION"
    RETURNED_IN_USED_CONDITION = "RETURNED_IN_USED_CONDITION"
    RETURNED_WITH_MISSING_PARTS = "RETURNED_WITH_MISSING_PARTS"
