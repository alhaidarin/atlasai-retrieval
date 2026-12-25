"""AtlasAI retrieval API."""
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, jsonify, request

from app.auth import TenantAccessDenied, tenant_for_key
from app.retrieval import retrieve
from app.version import RELEASE

ACCESS_LOG = Path("logs/access.jsonl")


def write_log(request_id, caller, owner, status, document_id):
    ACCESS_LOG.parent.mkdir(exist_ok=True)
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "request_id": request_id,
        "release": RELEASE,
        "caller": caller,
        "owner": owner,
        "status": status,
        "document": document_id,
    }
    with ACCESS_LOG.open("a", encoding="utf-8") as log:
        log.write(json.dumps(entry) + "\n")


def create_app():
    app = Flask(__name__)

    @app.post("/v1/retrieve")
    def retrieve_endpoint():
        request_id = f"req-{uuid.uuid4().hex[:4]}"
        caller = tenant_for_key(request.headers.get("X-API-Key"))
        if caller is None:
            return jsonify(error="unknown API key", request_id=request_id), 401

        body = request.get_json(silent=True) or {}
        owner, query = body.get("tenant"), body.get("query")
        if owner not in ("tenant_a", "tenant_b") or not query:
            return jsonify(error="tenant and query are required",
                           request_id=request_id), 400

        try:
            document = retrieve(caller, owner, query)
        except TenantAccessDenied:
            write_log(request_id, caller, owner, 403, None)
            return jsonify(error="forbidden", request_id=request_id), 403

        write_log(request_id, caller, owner, 200, document["id"])
        return jsonify(document=document["id"], text=document["text"],
                       request_id=request_id), 200

    return app
