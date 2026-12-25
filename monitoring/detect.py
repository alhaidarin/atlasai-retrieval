"""Alert rule: a customer successfully received another customer's document."""
import json
import os
from pathlib import Path

LOG = Path("logs/access.jsonl")
ALERT_FILE = Path("logs/alert.md")


def find_leaks(lines):
    events = [json.loads(line) for line in lines if line.strip()]
    return [e for e in events if e["status"] == 200 and e["caller"] != e["owner"]]


def alert_text(event):
    return f"""**Severity:** High
**Rule:** `cross-tenant-retrieval`

| Field | Value |
|---|---|
| Detected in log at | {event['time']} |
| Request ID | `{event['request_id']}` |
| Release | `{event['release']}` |
| Caller | `{event['caller']}` |
| Data owner | `{event['owner']}` |
| HTTP status | `{event['status']}` |
| Document returned | `{event['document']}` |

### Triage
- [ ] Owner assigned
- [ ] Triage started
- [ ] Customer exposure assessed
- [ ] Fix released and retested
"""


def main():
    leaks = find_leaks(LOG.read_text(encoding="utf-8").splitlines())
    if leaks:
        event = leaks[-1]
        ALERT_FILE.write_text(alert_text(event), encoding="utf-8")
        print(f"ALERT cross-tenant-retrieval {event['request_id']} {event['release']}")
    else:
        print("No cross-tenant access found")

    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as f:
            f.write(f"alert={'true' if leaks else 'false'}\n")


if __name__ == "__main__":
    main()
