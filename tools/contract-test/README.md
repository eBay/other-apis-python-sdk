# SDK contract regression

A language-neutral runner generates deterministic fixtures from each OpenAPI
spec and, when present, the base GraphQL schema and the SDK's GraphQL
operations. It starts a loopback mock server and runs an SDK adapter that calls
public SDK methods against it. It then checks the requests the SDK sent and the
results it decoded — no production credentials or live eBay calls needed.

## Workflow layout

From the repository root:

```text
.github/
|-- workflows/
|   |-- contract-regression.yml   CI entry point (push, pull request, manual)
|   `-- python-contract.yml       Reusable Python job
`-- actions/contract-test/
    `-- action.yml                Node setup, self-tests, runner launch
tools/contract-test/
|-- lib/
|   |-- runner.cjs                Fixtures, mock, and comparison
|   |-- graphql.cjs               GraphQL fixtures
|   `-- test_runner.cjs           Runner tests
`-- adapters/python/
    |-- adapter.py                Public Python SDK calls
    |-- sdk_values.py             Argument conversion and result decoding
    `-- test_adapter.py           Adapter tests
```

> **Key point:** [`contract-regression.yml`](../../.github/workflows/contract-regression.yml)
> calls the reusable [`python-contract.yml`](../../.github/workflows/python-contract.yml),
> which installs the SDK and tests the adapter before invoking the shared
> [`action.yml`](../../.github/actions/contract-test/action.yml).

## Execution flow

```mermaid
sequenceDiagram
  participant C as CI action or local CLI
  participant R as Runner and mock
  participant A as Python adapter
  participant S as SDK package (src)

  C->>R: Run with specs, GraphQL paths, and adapter command
  R->>R: Generate fixtures and start loopback mock
  R->>A: Spawn with case manifest and results path
  loop Cases in order
    A->>S: Await public SDK method
    S->>R: HTTP request to mock
    R-->>S: Fixture HTTP response
    S-->>A: Decoded result or exception
  end
  A-->>R: Write results and exit
  R->>R: Compare requests and results against fixtures
  R-->>C: Case summary and exit code
```

1. **Generate cases.** For each REST operation, use the lowest 2xx response;
   `--errors` adds the lowest declared 4xx. Each GraphQL operation yields a
   fixture for each reachable outer union member branch (one if there are no
   such unions), used twice: once through the typed wrapper and once through
   `execute_raw_unsafe`.
2. **Serve and record.** The mock selects a fixture by `X-Contract-Case-Id`
   and records the request. Unknown or duplicate IDs receive 500.
3. **Call the SDK.** The adapter records the decoded response, 4xx status and
   error body, or an error for each case.
4. **Compare.** HTTP method, path, declared query/header values, bearer token,
   non-null request body, and non-null expected response fields. Objects may
   have extra fields; arrays must match in length and order.

## Integration

```yaml
jobs:
  contract:
    uses: ./.github/workflows/python-contract.yml
    with:
      include-errors: ${{ inputs.include-errors || false }}
```

The reusable workflow sets up Python 3.13, runs `pip install .` for the SDK's
dependencies, and runs the adapter tests. The adapter imports the SDK package
from `src`, so it tests the checkout rather than an installed copy. Defaults:
`spec-directory: specs/openapi`, `graphql-schema: specs/eBay_Graph.graphqls`,
and `graphql-operations` is the one `src/<package>/graphql/operations`
directory. Without that directory the job runs REST only; with the directory
but no schema, the action logs `SKIP GraphQL`. If the facade exposes a
`graphql` client but no GraphQL cases were generated, the adapter fails, so
losing the operations or schema cannot silently drop GraphQL coverage.

- **Discovery:** The package is the one directory under `src` with an
  `__init__.py` (`package` to override). The configuration is the exported
  class whose constructor takes `allowed_hosts` and `*_base_url` arguments
  (`config-class`). The facade is the exported class that, built from that
  configuration, holds instances of other exported classes (`client-class`).
- **Configuration:** The adapter reads each `*_base_url` default, keeps its
  path, and points it at `http://127.0.0.1:<port>`. It passes
  `allowed_hosts=["127.0.0.1"]` and calls `set_access_token("contract-token")`.
  For unusual paths, set `base-urls`, for example
  `'{"account_v1_base_url":"/sell/account/v1"}'`.
- **Binding:** REST cases require the facade attribute the generator names
  after the spec file (`account-v1.json` → `account_v1`) and call the
  snake_cased `operationId` on it. Arguments are read from the method signature
  and passed by keyword. Every declared path, query, and header parameter
  except `Content-Type`, `Accept`, and `Content-Language` must bind to the
  argument the generator names it (`X-EBAY-C-MARKETPLACE-ID` →
  `x_ebay_c_marketplace_id`), so a wrapper that drops or renames one fails;
  values are converted to the annotated type (`int`, `bool`, enums, lists). The
  generator leaves those three headers to the transport: they bind when
  exposed, and an unexposed `Content-Language` travels in
  `RequestOptions.add_header`, which otherwise carries only
  `X-Contract-Case-Id`. Every case must put that header on the wire, so a
  wrapper that drops `request_options` fails. JSON bodies are parsed into the
  annotated Kiota model; binary and multipart bodies are passed as `bytes`.
  Only a bodyless POST, PUT, or PATCH with `Content-Length` or `Content-Range`,
  which the generator gives an undeclared binary body, is sent `b""`.
- **Results:** Kiota models are serialized with Kiota's JSON writer, typed
  fields only: Kiota's `additional_data` catch-all is dropped from requests and
  responses, so a model that no longer decodes a declared property fails
  instead of echoing the fixture. UTC offsets `+00:00` are reported as `Z`, as
  the fixtures write them.
- **Transport:** The adapter clears proxy environment variables and wraps
  `httpx` client `send` so requests outside the mock origin, requests routed
  through a proxy or mount, and redirects fail.
- **GraphQL:** Typed cases call `graphql.<operation file stem in snake_case>`,
  which must accept `access_token` and `request_options`, bind each operation
  variable to its snake_cased argument through pydantic, and compare the root field of `model_dump(mode="json", by_alias=True)`; raw
  cases call `graphql.execute_raw_unsafe(query, variables, None,
request_options)`. GraphQL error responses are not exercised.
- **Errors:** With `include-errors`, the adapter reports the
  `response_status_code` found by following explicit exception causes (not an
  implicit `__context__`) and the Kiota error model
  when the generated request builder maps one; otherwise the error body is
  `null`, so error cases with a declared body fail. Keep `include-errors`
  opt-in.

## Run locally

From the SDK repository root, with Python 3.9+ and Node.js 22+:

```sh
python -m pip install .
python -m unittest discover -s tools/contract-test/adapters/python -p 'test_*.py'
npm ci --prefix tools/contract-test
node --test tools/contract-test/lib/test_runner.cjs
node tools/contract-test/lib/runner.cjs \
  --spec-directory specs/openapi \
  --graphql-operations src/<package>/graphql/operations \
  --graphql-schema specs/eBay_Graph.graphqls \
  -- python tools/contract-test/adapters/python/adapter.py
```

Omit the two GraphQL flags when the SDK has no
`src/<package>/graphql/operations`. Add `--errors` before `--spec-directory`
to exercise declared 4xx responses.

## Adapter protocol

- **Input (`CONTRACT_CASES`):** Path to `{ "port": 12345, "cases": [...] }`.
- **Output (`CONTRACT_RESULTS`):** Path to a JSON array, one result per case in
  order: `{ "response": ... }`, `{ "status": <4xx>, "response": ... }`, or
  `{ "error": "reason" }`.
- **Adapter contract:** Call the public SDK on `http://127.0.0.1:<port>` using
  bearer `contract-token` and `X-Contract-Case-Id: <id>`. Report the
  SDK-decoded response, never the expected fixture.

## Limits

One required-field success fixture per operation; `--errors` adds its first
4xx. `readOnly`/`writeOnly` fields are skipped. Optional-field combinations,
other statuses, and pagination are not covered. `204` has no body; a bare
`type: object` response is counted but not compared. Binary responses are not
compared. Do not put secrets in contract specs.
