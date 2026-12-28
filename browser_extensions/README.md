# Browser extension compatibility

The extension source lives at https://github.com/arjenbos/ha-postnl-browser-extensions.

The Auth0 public client redirects to
`nl.tpp.mobile.android://login.postnl.nl/android/nl.tpp.mobile.android/callback`.
Home Assistant cannot receive this mobile URI directly. The extension must forward
its query parameters (including `code` and `state`) to
`https://my.home-assistant.io/redirect/oauth`. Keep the registered mobile redirect
in the authorization request and token exchange; changing it to a Home Assistant
URL requires a client registration that permits that URL.

The upstream Chrome and Firefox handlers currently recognize only
`postnl://login`. Apply the included patch from the extension repository root:

```sh
git apply /path/to/ha_postnl/browser_extensions/auth0-callback.patch
```

Reload the unpacked extension, or rebuild/reinstall the Firefox extension, before
starting setup or reauthentication. Existing `.postnl.nl` host permissions cover
the new login endpoint. The patch changes both handlers to the new callback;
it does not retain support for older integration versions.

The extension is needed only for interactive login; polling and refresh tokens
work directly between Home Assistant and PostNL.
