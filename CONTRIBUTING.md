# Contributing

This SDK is maintained by eBay. Changes should keep the public client behavior stable and must not include access tokens, secrets, or confidential data.

## Setup

Python 3.9 or later is required.

```bash
python -m pip install '.[dev]'
```

## Checks

Run these before opening a change:

```bash
ruff check src
python -m pyright
python -m build --wheel
```

## Generated code

Do not hand-edit files under `generated_kiota/` or `generated/graphql_client/`. Change the source specification or generator and regenerate instead.

## License

Contributions are licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
