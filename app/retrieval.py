from app.auth import TenantAccessDenied
from app.vector_store import search


def retrieve(caller, owner, query):
    """Find the document that best answers the customer's query."""
    return search(owner, query)
