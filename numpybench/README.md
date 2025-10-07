
# NumPy Benchmarking Platform

This project benchmarks a deep neural network built using only NumPy (no TensorFlow/PyTorch), across CPU, GPU, and Mobile (Termux/Pydroid) devices.

## 📦 Features

- Pure NumPy-based deep neural network (784-512-256-128-10)
- Dataset: MNIST (loaded via NumPy)
- Command-line interface for device selection: `--device=cpu|gpu|mobile`
- Logs metrics: training time, accuracy, device stats
- Real-time monitoring dashboard via Flask
- API endpoint for mobile log uploads
- Chart.js graph for training time and accuracy trends

## 🚀 Usage

### 1. Install dependencies

```bash
pip install flask psutil
```

### 2. Run benchmark

```bash
python benchmark_runner.py --device=cpu
python benchmark_runner.py --device=gpu
```

### 3. View dashboard

```bash
cd dashboard
python app.py
```

Go to `http://localhost:5050`

### 4. Upload log from Mobile via Termux

```bash
curl -X POST -H "Content-Type: application/json" \
     -d @latest.json http://<pc-ip>:5050/api/upload
```

## 🗂 Folder Structure

```
├── benchmark_runner.py
├── model/
│   └── neuralnet_numpy.py
├── utils/
│   └── mnist_loader.py
├── system_profiler/
│   ├── local_profiler.py
│   └── mobile_profiler.py
├── dashboard/
│   ├── app.py
│   ├── templates/
│   │   └── dashboard.html
│   └── static/
│       └── dashboard.js
├── logs/
│   ├── latest.json
│   └── all_runs.csv
```

## ✅ Logs

- `logs/latest.json` → current run log
- `logs/all_runs.csv` → all past benchmarks

---

MIT License
