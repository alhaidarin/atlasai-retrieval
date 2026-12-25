"""Send sample customer traffic to the current release, writing the access log."""
from app.main import create_app
from app.version import RELEASE

TRAFFIC = [
    ("demo-key-a", "tenant_a", "onboarding guide"),
    ("demo-key-b", "tenant_b", "incident runbook"),
    ("demo-key-a", "tenant_a", "contract terms"),
    ("demo-key-a", "tenant_b", "renewal pricing terms"),   # asks for B's data as A
    ("demo-key-b", "tenant_b", "renewal pricing"),
]


def main():
    client = create_app().test_client()
    print(f"Replaying {len(TRAFFIC)} requests against {RELEASE}")
    for key, tenant, query in TRAFFIC:
        reply = client.post("/v1/retrieve", headers={"X-API-Key": key},
                            json={"tenant": tenant, "query": query})
        print(f"  {reply.json['request_id']}  {tenant}  HTTP {reply.status_code}")


if __name__ == "__main__":
    main()
