"""Constants for the PostNL integration."""

from homeassistant.const import Platform

DOMAIN = "postnl"
CONF_DELIVERED_RETENTION_DAYS = "delivered_retention_days"
DEFAULT_DELIVERED_RETENTION_DAYS = 0
PLATFORMS = [Platform.SENSOR]
# Auth0 configuration from the PostNL Android app and OIDC discovery document.
POSTNL_AUTH_URL = "https://login.postnl.nl/authorize"
POSTNL_CLIENT_ID = "0KYkyWl0wew9zgxAK3VXYcxkHajBRbyU"
POSTNL_REDIRECT_URI = (
    "nl.tpp.mobile.android://login.postnl.nl/android/nl.tpp.mobile.android/callback"
)
POSTNL_SCOPE = (
    "openid profile email offline_access poa-profiles-api "
    "pwb-adresverzoek-api pwb-mobile-api"
)
POSTNL_TOKEN_URL = "https://login.postnl.nl/oauth/token"
