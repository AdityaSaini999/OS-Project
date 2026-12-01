from flask import Flask, render_template, jsonify
from os_engine import ProcessMonitor
from ai_engine import AnomalyDetector

app = Flask(__name__)

# Initialize both engines once when the server starts
monitor = ProcessMonitor()
detector = AnomalyDetector()

# Prime psutil's CPU baseline snapshot immediately at startup
monitor.get_all_processes()

# Route 1: Serves the frontend HTML dashboard
@app.route('/')
def home():
    return render_template('index.html')

# Route 2: Live JSON API endpoint polled by the frontend
@app.route('/api/processes')
def get_processes():
    raw_processes = monitor.get_all_processes()
    analyzed_processes = detector.detect_anomalies(raw_processes)

    # Sort so anomalies appear at the very top, followed by highest CPU usage
    analyzed_processes.sort(
        key=lambda p: (p["is_anomaly"], p["cpu_percent"]),
        reverse=True
    )

    return jsonify(analyzed_processes)

if __name__ == '__main__':
    app.run(debug=True)