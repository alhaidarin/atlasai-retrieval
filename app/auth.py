"""Works out which tenant is calling. The keys are fake demo values."""

DEMO_KEYS = {
    "demo-key-a": "tenant_a",
    "demo-key-b": "tenant_b",
}


class TenantAccessDenied(Exception):
    """The caller asked for data that belongs to another tenant."""


def tenant_for_key(api_key):
    return DEMO_KEYS.get(api_key)
