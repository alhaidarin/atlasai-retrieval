def test_own_documents(ask):
    """Customer A can retrieve customer A's documents."""
    response = ask("demo-key-a", tenant="tenant_a")

    assert response.status_code == 200
    assert response.json["document"] == "tenant_a_doc_002"
