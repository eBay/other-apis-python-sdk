# Other APIs Python SDK

Python client for eBay Identity, International Shipping, Translation, and VeRO APIs.

## Requirements

- Python 3.9 or later
- An eBay user access token for the APIs you call

## Installation

Install from [PyPI](https://pypi.org/project/ebay-other-apis-python-sdk/):

```bash
pip install ebay-other-apis-python-sdk
```

## Usage

```python
from ebay_other_apis import OtherApisClient, OtherApisConfiguration

config = OtherApisConfiguration()
config.set_access_token("<user access token>")
client = OtherApisClient(config)
```

The facade exposes `client.identity`, `client.international_shipping`, `client.translation`, `client.vero`, `client.vero_api_v2`. Pass the token at runtime. Do not commit it.

## Support

Questions and defects can be reported through this repository's issue tracker.

## License

This project is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
