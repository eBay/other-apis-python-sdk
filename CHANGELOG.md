# ChangeLog

## 1.0.0 (11/26/2026)

### Breaking changes

- eBay decommissioned the VeRO API v1 on September 30, 2026, so it is removed. Use the VeRO API v2.

- The following clients were removed:
  - `VeroClient`
- The following members were removed from `OtherApisClient`:
  - `vero`

- Removed the `http_allowed_hosts` argument of `OtherApisConfiguration`. Plain `http` is now accepted only for loopback hosts (`127.0.0.1`, `::1` or `localhost`) that are in `allowed_hosts`; add the host there instead.

### Security

- The Kiota auth provider no longer returns the access token for an untrusted URL.

### Added

- `OtherApisConfiguration.is_trusted_url(url)` and `LOOPBACK_HOSTS` in `ebay_other_apis.configuration`. A URL is trusted when its host is in `allowed_hosts` and it uses `https`, or `http` on a loopback host.

### Changed

- Updated the `international-shipping` OpenAPI document to the latest definitions.
- `get_allowed_hosts()` returns hosts lowercased and without IPv6 brackets, so `[::1]` and `::1` match.
- A rejected base URL now says whether the scheme or the host is not trusted.
