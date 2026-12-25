import pytest

from app import main


@pytest.fixture
def ask(tmp_path, monkeypatch):
    """Send a retrieval request to the API as a given customer."""
    monkeypatch.setattr(main, "ACCESS_LOG", tmp_path / "access.jsonl")
    client = main.create_app().test_client()

    def _ask(api_key, tenant):
        return client.post(
            "/v1/retrieve",
            headers={"X-API-Key": api_key},
            json={"tenant": tenant, "query": "renewal pricing terms"},
        )

    return _ask
