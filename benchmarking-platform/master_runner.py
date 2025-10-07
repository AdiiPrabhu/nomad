import json, csv, os
from datetime import datetime
from system_profiler.local_profiler import get_local_profile
from model_benchmarks.mnist_ffnn import run_mnist_ffnn

LOG_FOLDER = 'logs'
CSV_LOG = os.path.join(LOG_FOLDER, 'all_runs.csv')
JSON_LOG = os.path.join(LOG_FOLDER, 'latest.json')

def log_to_files(data):
    os.makedirs(LOG_FOLDER, exist_ok=True)

    # JSON
    with open(JSON_LOG, 'w') as f:
        json.dump(data, f, indent=2)

    # CSV append
    is_new = not os.path.exists(CSV_LOG)
    with open(CSV_LOG, 'a', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=data.keys())
        if is_new:
            writer.writeheader()
        writer.writerow(data)

def run_benchmark():
    print("🔍 Collecting system profile...")
    system_info = get_local_profile()

    print("🚀 Running MNIST FFNN benchmark...")
    benchmark_results = run_mnist_ffnn(device=system_info['compute_device'])

    # Merge & log
    full_log = {**system_info, **benchmark_results}
    log_to_files(full_log)

    print(f"✅ Benchmark complete. Logged to {CSV_LOG} and {JSON_LOG}")

if __name__ == '__main__':
    run_benchmark()
