import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / 'data_files' / 'sensors.csv'
RESULTS_DIR = BASE_DIR / 'results'
RESULTS_DIR.mkdir(exist_ok=True)


def load_data():
    data = np.loadtxt(DATA_FILE, delimiter=',', dtype=np.float64)

    if data.shape != (120, 140):
        raise ValueError('Неправильний розмір матриці')

    return data


def create_sectors(data):
    sectors = data.reshape(12, 10, 14, 10).transpose(0, 2, 1, 3)
    return sectors


if __name__ == '__main__':
    data = load_data()
    sectors = create_sectors(data)

    print('Розмір матриці:', data.shape)
    print('Розмір секторів:', sectors.shape)
    print('Кількість датчиків:', data.size)
    print('View:', np.shares_memory(data, sectors))
