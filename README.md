# idmaker3.0

## Automatic version update

The application checks `https://version.ggwhitehawk.com/live/ver.php` at startup and every 30 minutes.
When `remote_version` or `latest_release_version` changes, the in-memory client and release versions are updated
for subsequent requests. A failed version check leaves the existing values unchanged.

## Random nickname generation

Before account registration, the application requests a random nickname from
`https://loginbp.ppmainecoonghj.com/GenerateNickname`. If the endpoint is unavailable or returns an invalid
nickname, account creation falls back to the configured local nickname prefix.