"""Exceptions package."""

from __future__ import annotations

from .graphql_exception import GraphQLException
from .other_apis_exception import OtherApisException

__all__ = [
    "GraphQLException",
    "OtherApisException",
]
