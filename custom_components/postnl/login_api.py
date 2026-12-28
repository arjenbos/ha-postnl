"""Asynchronous PostNL account information requests."""

from .api import JsonObject, PostNLAPI


class PostNLLoginAPI(PostNLAPI):
    """Retrieve the account behind a PostNL access token."""

    base_url = "https://login.postnl.nl"

    async def userinfo(self) -> JsonObject:
        """Return user information for the authenticated account."""
        return await self.request("GET", f"{self.base_url}/userinfo")
