
from flask import Flask, render_template, jsonify, request
import json, csv, os

app = Flask(__name__, template_folder="templates", static_folder="static")

LOG_DIR = "../logs"
LATEST_JSON = os.path.join(LOG_DIR, "latest.json")
CSV_LOG = os.path.join(LOG_DIR, "all_runs.csv")

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/api/latest")
def api_latest():
    with open(LATEST_JSON) as f:
        return jsonify(json.load(f))

@app.route("/api/history")
def api_history():
    with open(CSV_LOG) as f:
        reader = csv.DictReader(f)
        return jsonify(list(reader))

@app.route("/api/upload", methods=['POST'])
def api_upload():
    os.makedirs(LOG_DIR, exist_ok=True)
    data = request.get_json()
    with open(LATEST_JSON, 'w') as f:
        json.dump(data, f, indent=2)
    write_header = not os.path.exists(CSV_LOG)
    with open(CSV_LOG, 'a', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=data.keys())
        if write_header:
            writer.writeheader()
        writer.writerow(data)
    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(debug=True, port=5050)
