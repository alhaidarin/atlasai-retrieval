"""A small in-memory vector index. Text becomes word-count vectors."""
import math
from collections import Counter

from app.documents import DOCUMENTS


def _embed(text):
    return Counter(text.lower().split())


def _similarity(a, b):
    dot = sum(a[word] * b[word] for word in a)
    size = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(
        sum(v * v for v in b.values()))
    return dot / size if size else 0.0


def search(owner, query):
    """Return the best matching document that belongs to `owner`."""
    query_vector = _embed(query)
    owned = [doc for doc in DOCUMENTS if doc["tenant_id"] == owner]
    return max(owned, key=lambda doc: _similarity(query_vector, _embed(doc["text"])))
