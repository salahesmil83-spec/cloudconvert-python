import os
from typing import Optional

class ShopifyAdapter:
    """Minimal Shopify adapter stub. Reads credentials from environment variables.

    This is a safe placeholder. Do NOT commit real credentials. Provide them
    via GitHub Secrets or a secure Key Vault.
    """

    def __init__(self):
        self.api_key = os.getenv("SHOPIFY_API_KEY")
        self.api_secret = os.getenv("SHOPIFY_API_SECRET")

    def is_configured(self) -> bool:
        return bool(self.api_key and self.api_secret)

    def get_client(self) -> Optional[object]:
        """Return a client instance when configured, otherwise None.

        Implement actual client creation here when integrating with real Shopify keys.
        """
        if not self.is_configured():
            return None
        # Placeholder: return a lightweight dict to represent a client in tests
        return {"api_key": "<REDACTED>", "api_secret": "<REDACTED>"}

    def fetch_products(self, limit: int = 10):
        """Stub that simulates product fetching.

        When configured, replace this with real API calls.
        """
        client = self.get_client()
        if client is None:
            raise RuntimeError("ShopifyAdapter is not configured. Set SHOPIFY_API_KEY and SHOPIFY_API_SECRET as environment variables.")
        # Return a fake product list for local testing
        return [{"id": i, "title": f"product-{i}"} for i in range(1, limit + 1)]
