from flask import Flask, render_template, jsonify
import json, csv

app = Flask(__name__)

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/latest')
def latest():
    with open('../logs/latest.json') as f:
        return jsonify(json.load(f))

@app.route('/api/history')
def history():
    with open('../logs/all_runs.csv') as f:
        reader = csv.DictReader(f)
        return jsonify([row for row in reader])

if __name__ == '__main__':
    app.run(debug=True, port=5050)
