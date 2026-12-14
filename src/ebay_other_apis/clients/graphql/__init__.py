"""GraphQL clients package."""

from __future__ import annotations

from .dynamic_graphql_client import DynamicGraphQLClient
from .other_apis_graphql_client import OtherApisGraphQLClient

__all__ = [
    "DynamicGraphQLClient",
    "OtherApisGraphQLClient",
]
