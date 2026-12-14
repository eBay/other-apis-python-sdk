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

from typing import Any

from .async_base_client import AsyncBaseClient
from .user import User


def gql(q: str) -> str:
    return q


class OtherApisGraphQLGeneratedClient(AsyncBaseClient):
    async def user(self, **kwargs: Any) -> User:
        query = gql("""
            query User {
              user {
                username
                userIdLastChangedAt
                userIdChanged
                userId
                userCreatedAt
                registrationMarketPlace
                newUser
                individualIdentityProfile {
                  email
                  lastName
                  firstName
                  middleName
                  primaryPhone {
                    dialCode
                    countryCode
                    phoneNumber
                    phoneNumberType
                  }
                  profileAddress {
                    __typename
                    addressLine1
                    addressLine2
                    city
                    countryCode
                    postalCode
                    stateOrProvince
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {}
        response = await self.execute(
            query=query, operation_name="User", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return User.model_validate(data)
