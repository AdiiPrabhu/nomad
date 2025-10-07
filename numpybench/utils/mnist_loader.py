
import numpy as np
import gzip
import os
import urllib.request

def download_and_parse():
    base = 'http://yann.lecun.com/exdb/mnist/'
    files = {
        'train_images': 'train-images-idx3-ubyte.gz',
        'train_labels': 'train-labels-idx1-ubyte.gz',
        'test_images':  't10k-images-idx3-ubyte.gz',
        'test_labels':  't10k-labels-idx1-ubyte.gz'
    }
    for name, url in files.items():
        if not os.path.exists(url):
            urllib.request.urlretrieve(base + url, url)

    def load_images(filename):
        with gzip.open(filename, 'rb') as f:
            data = np.frombuffer(f.read(), np.uint8, offset=16)
        return data.reshape(-1, 28*28) / 255.0

    def load_labels(filename):
        with gzip.open(filename, 'rb') as f:
            data = np.frombuffer(f.read(), np.uint8, offset=8)
        return np.eye(10)[data]  # One-hot encode

    return (
        load_images(files['train_images']),
        load_labels(files['train_labels']),
        load_images(files['test_images']),
        load_labels(files['test_labels'])
    )
