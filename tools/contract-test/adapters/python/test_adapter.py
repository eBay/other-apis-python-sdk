"""Self-tests for the Python contract adapter's binding rules. Standard library only."""

from __future__ import annotations

import asyncio
import enum
import sys
import unittest
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))

import adapter  # noqa: E402
import sdk_values  # noqa: E402


class RequestOptions:
    def __init__(self) -> None:
        self.headers: dict[str, str] = {}

    def add_header(self, name: str, value: str) -> None:
        self.headers[name] = value


class Marketplace(enum.Enum):
    EBAY_US = "EBAY_US"


async def get_privileges(
    *,
    limit: Optional[int] = None,
    x_ebay_c_marketplace_id: Optional[str] = None,
    access_token: Optional[str] = None,
    request_options: Optional[RequestOptions] = None,
) -> None: ...


async def get_privileges_without_marketplace(
    *,
    limit: Optional[int] = None,
    access_token: Optional[str] = None,
    request_options: Optional[RequestOptions] = None,
) -> None: ...


async def with_body(
    body: bytes,
    *,
    access_token: Optional[str] = None,
    request_options: Optional[RequestOptions] = None,
) -> None: ...


async def with_language(
    *,
    content_language: Optional[str] = None,
    access_token: Optional[str] = None,
    request_options: Optional[RequestOptions] = None,
) -> None: ...


async def with_enum_list(
    *,
    marketplaces: Optional[list[Marketplace]] = None,
    request_options: Optional[RequestOptions] = None,
) -> None: ...


async def without_options(*, limit: Optional[int] = None) -> None: ...


async def with_upload(
    body: bytes,
    *,
    content_length: Optional[str] = None,
    access_token: Optional[str] = None,
    request_options: Optional[RequestOptions] = None,
) -> None: ...


async def misnamed_marketplace(
    *,
    limit: Optional[int] = None,
    xebaycmarketplaceid: Optional[str] = None,
    access_token: Optional[str] = None,
    request_options: Optional[RequestOptions] = None,
) -> None: ...


def case(**overrides: object) -> dict:
    return {
        "id": "account-v1:GET:/privilege",
        "operationId": "getPrivileges",
        "method": "GET",
        "parameters": [
            {"name": "X-EBAY-C-MARKETPLACE-ID", "in": "header", "value": "EBAY_US"},
            {"name": "Content-Type", "in": "header", "value": "application/json"},
            {"name": "limit", "in": "query", "value": "10"},
        ],
        "hasRequestBody": False,
        "requestMediaType": None,
        "body": None,
        **overrides,
    }


class NamingTest(unittest.TestCase):
    def test_mirrors_generator_snake_case(self) -> None:
        self.assertEqual(adapter.python_method_name("getPrivileges"), "get_privileges")
        self.assertEqual(adapter.python_method_name("getItemByLegacyID"), "get_item_by_legacy_id")
        self.assertEqual(adapter.python_method_name("account-v1"), "account_v1")
        self.assertEqual(adapter.python_method_name("runGraphQLQuery"), "run_graphql_query")


class RestBindingTest(unittest.TestCase):
    def test_binds_declared_parameters_by_name(self) -> None:
        arguments = adapter.rest_arguments(get_privileges, case(), RequestOptions)
        self.assertEqual(arguments["x_ebay_c_marketplace_id"], "EBAY_US")
        self.assertEqual(arguments["limit"], 10)
        self.assertIsNone(arguments["access_token"])
        self.assertEqual(
            arguments["request_options"].headers,
            {"X-Contract-Case-Id": "account-v1:GET:/privilege"},
        )

    def test_fails_when_a_wrapper_drops_a_declared_parameter(self) -> None:
        with self.assertRaisesRegex(
            RuntimeError, "Unmapped spec parameters: X-EBAY-C-MARKETPLACE-ID"
        ):
            adapter.rest_arguments(get_privileges_without_marketplace, case(), RequestOptions)

    def test_fails_on_an_argument_the_spec_does_not_declare(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "not found in OpenAPI request: limit"):
            adapter.rest_arguments(get_privileges, case(parameters=[]), RequestOptions)

    def test_requires_request_options(self) -> None:
        parameters = [{"name": "limit", "in": "query", "value": "1"}]
        with self.assertRaisesRegex(RuntimeError, "no request_options"):
            adapter.rest_arguments(without_options, case(parameters=parameters), RequestOptions)

    def test_binds_a_path_parameter_named_body_before_the_body_role(self) -> None:
        parameters = [{"name": "body", "in": "path", "value": "item-1"}]
        arguments = adapter.rest_arguments(with_body, case(parameters=parameters), RequestOptions)
        self.assertEqual(arguments["body"], "item-1")

    def test_decodes_binary_bodies(self) -> None:
        body = {"mediaType": "application/octet-stream", "dataBase64": "AAE="}
        arguments = adapter.rest_arguments(
            with_body,
            case(
                parameters=[],
                hasRequestBody=True,
                requestMediaType="application/octet-stream",
                body=body,
            ),
            RequestOptions,
        )
        self.assertEqual(arguments["body"], b"\x00\x01")

    def test_sends_an_empty_body_only_for_undeclared_uploads(self) -> None:
        parameters = [{"name": "Content-Length", "in": "header", "value": "0"}]
        arguments = adapter.rest_arguments(
            with_upload, case(method="POST", parameters=parameters), RequestOptions
        )
        self.assertEqual(arguments["body"], b"")
        with self.assertRaisesRegex(RuntimeError, "not found in OpenAPI request: body"):
            adapter.rest_arguments(with_body, case(parameters=[]), RequestOptions)

    def test_binds_by_the_generated_keyword_only(self) -> None:
        with self.assertRaisesRegex(
            RuntimeError, "not found in OpenAPI request: xebaycmarketplaceid"
        ):
            adapter.rest_arguments(misnamed_marketplace, case(), RequestOptions)

    def test_content_language_binds_when_exposed(self) -> None:
        parameters = [{"name": "Content-Language", "in": "header", "value": "en-US"}]
        arguments = adapter.rest_arguments(
            with_language, case(parameters=parameters), RequestOptions
        )
        self.assertEqual(arguments["content_language"], "en-US")
        self.assertNotIn("Content-Language", arguments["request_options"].headers)

    def test_content_language_travels_in_request_options_when_not_exposed(self) -> None:
        parameters = [
            {"name": "limit", "in": "query", "value": "1"},
            {"name": "X-EBAY-C-MARKETPLACE-ID", "in": "header", "value": "EBAY_US"},
            {"name": "Content-Language", "in": "header", "value": "en-US"},
        ]
        arguments = adapter.rest_arguments(
            get_privileges, case(parameters=parameters), RequestOptions
        )
        self.assertEqual(arguments["request_options"].headers["Content-Language"], "en-US")

    def test_converts_enum_lists(self) -> None:
        parameters = [{"name": "marketplaces", "in": "query", "value": ["EBAY_US"]}]
        arguments = adapter.rest_arguments(
            with_enum_list, case(parameters=parameters), RequestOptions
        )
        self.assertEqual(arguments["marketplaces"], [Marketplace.EBAY_US])


class ClientLookupTest(unittest.TestCase):
    def test_requires_the_attribute_named_after_the_spec_file(self) -> None:
        class Client:
            async def get_privileges(self) -> None: ...

        class Facade:
            def __init__(self, **clients: object) -> None:
                vars(self).update(clients)

        client = Client()
        self.assertIs(
            adapter.find_client(Facade(account_v1=client), "account-v1", "get_privileges"), client
        )
        for name in ("wrong", "_account_v1", "accountV1"):
            with self.assertRaisesRegex(RuntimeError, "no client attribute account_v1"):
                adapter.find_client(Facade(**{name: client}), "account-v1", "get_privileges")
        with self.assertRaisesRegex(RuntimeError, "account_v1 has no method get_privileges"):
            adapter.find_client(Facade(account_v1=object()), "account-v1", "get_privileges")


class ResultTest(unittest.TestCase):
    def test_normalizes_utc_offsets(self) -> None:
        self.assertEqual(
            sdk_values.normalize({"at": ["2026-01-02T03:04:05+00:00"]}),
            {"at": ["2026-01-02T03:04:05Z"]},
        )

    def test_reports_the_status_from_the_exception_chain(self) -> None:
        class ApiError(Exception):
            response_status_code = 404

        try:
            try:
                raise ApiError()
            except ApiError as cause:
                raise RuntimeError("wrapped") from cause
        except RuntimeError as error:
            self.assertEqual(adapter.error_result(error), {"status": 404, "response": None})

    def test_ignores_a_status_from_an_implicit_context(self) -> None:
        class ApiError(Exception):
            response_status_code = 404

        try:
            try:
                raise ApiError()
            except ApiError:
                raise AttributeError("broken handler")  # noqa: B904
        except AttributeError as error:
            self.assertIsNone(adapter.error_result(error))

    def test_clears_kiota_additional_data_recursively(self) -> None:
        class Model:
            def __init__(self, child: object = None) -> None:
                self.additional_data = {"undeclared": True}
                self.child = child

            def get_field_deserializers(self) -> dict:
                return {}

        model = sdk_values.without_additional_data(Model([Model()]))
        self.assertEqual(model.additional_data, {})
        self.assertEqual(model.child[0].additional_data, {})


class TransportTest(unittest.TestCase):
    def test_blocks_requests_outside_the_mock(self) -> None:
        try:
            import httpx
        except ImportError:
            self.skipTest("httpx is not installed")
        original = httpx.AsyncClient.send
        try:
            adapter.confine_httpx(1)

            async def call() -> None:
                async with httpx.AsyncClient() as client:
                    await client.get("https://api.ebay.com/x")

            with self.assertRaisesRegex(RuntimeError, "outside the contract mock"):
                asyncio.run(call())

            async def proxied() -> None:
                async with httpx.AsyncClient(proxy="http://127.0.0.1:2") as client:
                    await client.get("http://127.0.0.1:1/x")

            with self.assertRaisesRegex(RuntimeError, "routed through a proxy"):
                asyncio.run(proxied())
        finally:
            httpx.AsyncClient.send = original


if __name__ == "__main__":
    unittest.main()
