import torch
import torch.nn as nn
import torchvision
import time

def run_mnist_ffnn(device='gpu'):
    device = torch.device(device)
    train_loader = torch.utils.data.DataLoader(
        torchvision.datasets.MNIST('./data', train=True, download=True,
                                   transform=torchvision.transforms.ToTensor()),
        batch_size=64, shuffle=True
    )

    model = nn.Sequential(
        nn.Flatten(),
        nn.Linear(784, 128),
        nn.ReLU(),
        nn.Linear(128, 10)
    ).to(device)

    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
    criterion = nn.CrossEntropyLoss()

    start = time.time()
    for _ in range(2):  # keep short
        for x, y in train_loader:
            x, y = x.to(device), y.to(device)
            loss = criterion(model(x), y)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
    end = time.time()

    return {
        "model": "FFNN",
        "dataset": "MNIST",
        "epochs": 2,
        "batch_size": 64,
        "train_time_sec": round(end - start, 2),
    }
