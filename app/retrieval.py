from app.auth import TenantAccessDenied
from app.vector_store import search


def retrieve(caller, owner, query):
    """Find the document that best answers the customer's query."""
    if owner != caller:
        raise TenantAccessDenied(owner)
    return search(owner, query)
