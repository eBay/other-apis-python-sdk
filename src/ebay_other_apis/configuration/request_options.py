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
"""Per-call request options for custom headers.

Headers set here override defaults from OtherApisConfiguration.
"""

from __future__ import annotations


class RequestOptions:
    def __init__(self) -> None:
        self._headers: dict[str, str] = {}

    def get_headers(self) -> dict[str, str]:
        return self._headers

    def add_header(self, name: str, value: str) -> None:
        if name == "":
            raise ValueError("Header name must not be empty")
        lowered = name.lower()
        if lowered == "authorization":
            raise ValueError("Authorization header cannot be overridden via RequestOptions")
        if contains_line_separator(name) or contains_line_separator(value):
            raise ValueError("Header name and value must not contain CR, LF, or null bytes")
        self._headers[name] = value

    def remove_header(self, name: str) -> None:
        self._headers.pop(name, None)

    def clear_headers(self) -> None:
        self._headers.clear()


def contains_line_separator(value: str) -> bool:
    return "\r" in value or "\n" in value or "\0" in value
