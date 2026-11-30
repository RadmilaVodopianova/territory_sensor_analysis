import numpy as np


def clean_sector(sector: np.ndarray) -> None:
    median = np.nanmedian(sector)

    # Замінюємо аномальні температури, не створюючи копію сектора.
    # NaN залишаємо як ознаку несправного датчика.
    invalid_mask = (sector < median - 10) | (sector > median + 10)
    sector[invalid_mask] = median


def clean_all_sectors(all_sectors: np.ndarray) -> None:
    for row in range(all_sectors.shape[0]):
        for col in range(all_sectors.shape[1]):
            clean_sector(all_sectors[row, col])
