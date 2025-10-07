
import time, json, csv, os, argparse
from model.neuralnet_numpy import NumPyNeuralNet
from utils.mnist_loader import download_and_parse
from system_profiler.local_profiler import get_local_profile

def benchmark(device='cpu'):
    X_train, Y_train, X_test, Y_test = download_and_parse()
    model = NumPyNeuralNet(784, [512, 256, 128], 10)

    start = time.time()
    for epoch in range(2):
        model.forward(X_train)
        model.backward(X_train, Y_train, lr=0.1)
    duration = time.time() - start

    preds = model.forward(X_test)
    acc = model.accuracy(preds, Y_test)

    log = {
        **get_local_profile(device),
        "model": "CustomNN",
        "dataset": "MNIST",
        "train_time_sec": round(duration, 2),
        "accuracy": round(acc * 100, 2),
        "epochs": 2
    }

    os.makedirs("logs", exist_ok=True)
    with open("logs/latest.json", "w") as f:
        json.dump(log, f, indent=2)

    csv_path = "logs/all_runs.csv"
    write_header = not os.path.exists(csv_path)
    with open(csv_path, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=log.keys())
        if write_header:
            writer.writeheader()
        writer.writerow(log)

    print(f"✅ Benchmark complete: Accuracy {acc:.4f}, Time {duration:.2f}s")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--device', choices=['cpu', 'gpu', 'mobile'], default='cpu')
    args = parser.parse_args()
    benchmark(args.device)
