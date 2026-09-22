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
"""Ambient per-call token carrier using ContextVar.

Python equivalent of a ThreadLocal. Preserves the value across await points.
"""

from __future__ import annotations

from contextlib import contextmanager
from contextvars import ContextVar
from typing import Generator


class TokenContext:
    CURRENT: ContextVar[str | None] = ContextVar("ebay_other_apis_access_token", default=None)

    @staticmethod
    @contextmanager
    def run_with(access_token: str | None) -> Generator[None, None, None]:
        token = TokenContext.CURRENT.set(access_token)
        try:
            yield
        finally:
            TokenContext.CURRENT.reset(token)

    @staticmethod
    def get() -> str | None:
        return TokenContext.CURRENT.get()
