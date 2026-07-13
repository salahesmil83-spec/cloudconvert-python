from typing import Dict

def shopify_test(shop: str, api_key: str = "<GH_SECRET:SHOPIFY_API_KEY>") -> Dict:
    """Stub for Shopify adapter demonstrating where to plug OAuth/keys.
    Replace placeholders by setting GitHub Secrets and configuring CI/CD."""
    return {"shop": shop, "status": "stub", "note": "configure SHOPIFY_API_KEY and SHOPIFY_API_SECRET as secrets"}
