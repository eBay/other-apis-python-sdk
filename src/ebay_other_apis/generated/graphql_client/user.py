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

from typing import Literal, Optional

from pydantic import Field

from .base_model import BaseModel
from .enums import CountryAlpha2Code, UserRegistrationMarketplace


class User(BaseModel):
    user: Optional["UserUser"]


class UserUser(BaseModel):
    username: Optional[str]
    user_id_last_changed_at: Optional[str] = Field(alias="userIdLastChangedAt")
    user_id_changed: Optional[bool] = Field(alias="userIdChanged")
    user_id: str = Field(alias="userId")
    user_created_at: Optional[str] = Field(alias="userCreatedAt")
    registration_market_place: Optional[UserRegistrationMarketplace] = Field(
        alias="registrationMarketPlace"
    )
    new_user: Optional[bool] = Field(alias="newUser")
    individual_identity_profile: Optional["UserUserIndividualIdentityProfile"] = Field(
        alias="individualIdentityProfile"
    )


class UserUserIndividualIdentityProfile(BaseModel):
    email: Optional[str]
    last_name: Optional[str] = Field(alias="lastName")
    first_name: Optional[str] = Field(alias="firstName")
    middle_name: Optional[str] = Field(alias="middleName")
    primary_phone: Optional["UserUserIndividualIdentityProfilePrimaryPhone"] = Field(
        alias="primaryPhone"
    )
    profile_address: Optional["UserUserIndividualIdentityProfileProfileAddress"] = (
        Field(alias="profileAddress")
    )


class UserUserIndividualIdentityProfilePrimaryPhone(BaseModel):
    dial_code: Optional[str] = Field(alias="dialCode")
    country_code: Optional[CountryAlpha2Code] = Field(alias="countryCode")
    phone_number: Optional[str] = Field(alias="phoneNumber")
    phone_number_type: Optional[str] = Field(alias="phoneNumberType")


class UserUserIndividualIdentityProfileProfileAddress(BaseModel):
    typename__: Literal["Address", "ProfileAddress"] = Field(alias="__typename")
    address_line_1: Optional[str] = Field(alias="addressLine1")
    address_line_2: Optional[str] = Field(alias="addressLine2")
    city: Optional[str]
    country_code: Optional[CountryAlpha2Code] = Field(alias="countryCode")
    postal_code: Optional[str] = Field(alias="postalCode")
    state_or_province: Optional[str] = Field(alias="stateOrProvince")


User.model_rebuild()
UserUser.model_rebuild()
UserUserIndividualIdentityProfile.model_rebuild()
