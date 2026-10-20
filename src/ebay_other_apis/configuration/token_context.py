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

from ..exceptions.other_apis_exception import OtherApisException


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


def resolve_access_token(explicit: str | None, fallback: str | None) -> str:
    """Resolve a bearer token without treating an explicit empty string as missing.

    An empty token is rejected. It does not fall through to another token source.
    """
    token = explicit if explicit is not None else TokenContext.get()
    if token is None:
        token = fallback
    if not token:
        raise OtherApisException(
            "No access token. Pass access_token or set "
            "OtherApisConfiguration.access_token."
        )
    return token
