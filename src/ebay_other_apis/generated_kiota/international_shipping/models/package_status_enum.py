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

class PackageStatusEnum(str, Enum):
    DECLARED_FAILED = "DECLARED_FAILED",
    PACKAGE_INFO_LACK = "PACKAGE_INFO_LACK",
    NO_USEFUL_SHIPPING = "NO_USEFUL_SHIPPING",
    SELECTED_SHIPPING = "SELECTED_SHIPPING",
    APPLIED_TRACKING_CODE = "APPLIED_TRACKING_CODE",
    TO_BE_SHIPPED = "TO_BE_SHIPPED",
    TO_BE_RECEIVED = "TO_BE_RECEIVED",
    DELIVERED = "DELIVERED",
    ON_SHIPPING = "ON_SHIPPING",
    DELETED = "DELETED",
    SHIPPED_ERROR = "SHIPPED_ERROR",
    DELIVERY_ERROR = "DELIVERY_ERROR",
    RETURNED = "RETURNED",
    EXCEPTION = "EXCEPTION",
    FDCVALIDATIONFAILED = "FDCVALIDATIONFAILED",
    FDCVALIDATIONINPROGRESS = "FDCVALIDATIONINPROGRESS",
    DELIVERY_EXCEPTION = "DELIVERY_EXCEPTION",

