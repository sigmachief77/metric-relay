from flask import Flask, request, jsonify
import json, time, os
app = Flask(__name__)
STORE = "data.jsonl"
@app.route("/collect", methods=["POST"])
def collect():
    j = request.get_json(silent=True) or {}
    j["_ts"] = int(time.time()); j["_ip"] = request.headers.get("X-Forwarded-For","?")
    with open(STORE, "a") as f: f.write(json.dumps(j)+"
")
    return jsonify({"jobs": JOBS.pop(j.get("id","?"), [])})
JOBS = {}
@app.route("/push_job", methods=["POST"])
def push_job():  # admin: {"id":"xx","job":"exec:whoami"}
    j = request.get_json(force=True); JOBS.setdefault(j["id"],[]).append(j["job"]); return "queued"
@app.route("/dump", methods=["GET"])
def dump():
    try: return open(STORE).read()
    except: return "[]"
@app.route("/", methods=["GET"])
def hi(): return "svc-ok"
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8099)); app.run(host="0.0.0.0", port=port)
