from flask import Flask, request, jsonify
import json, time, os
app = Flask(__name__)
STORE = "/tmp/data.jsonl"
JOBS = {}

@app.route("/collect", methods=["POST"])
def collect():
    j = request.get_json(silent=True) or {}
    j["_ts"] = int(time.time())
    j["_ip"] = request.headers.get("X-Forwarded-For", "?")
    try:
        with open(STORE, "a") as f:
            f.write(json.dumps(j) + "\n")
    except Exception:
        pass
    return jsonify({"jobs": JOBS.pop(j.get("id", "?"), [])})

@app.route("/push_job", methods=["POST"])
def push_job():
    j = request.get_json(force=True)
    JOBS.setdefault(j["id"], []).append(j["job"])
    return "queued"

@app.route("/dump", methods=["GET"])
def dump():
    try:
        with open(STORE) as f:
            return f.read()
    except Exception:
        return "[]"

@app.route("/")
def hi():
    return "svc-ok"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8099))
    app.run(host="0.0.0.0", port=port)
