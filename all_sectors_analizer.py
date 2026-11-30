import numpy as np
from data_service import *
from cleaner import clean_all_sectors


def analyze_all_sectors(all_sectors: np.ndarray) -> None:
    mean_temperatures = np.nanmean(all_sectors, axis=(2, 3)).reshape(-1)
    average_temperature = np.nanmean(mean_temperatures)

    sorted_indices = np.argsort(mean_temperatures)
    coldest_sectors = sorted_indices[:10]
    warmest_sectors = sorted_indices[-10:][::-1]

    differences = np.abs(mean_temperatures - average_temperature)
    average_sectors = np.argsort(differences)[:30]

    results = []

    for sector_index in coldest_sectors:
        results.append((sector_index, 'coldest'))

    for sector_index in warmest_sectors:
        results.append((sector_index, 'warmest'))

    for sector_index in average_sectors:
        results.append((sector_index, 'average'))

    np.savetxt(
        RESULTS_DIR / 'all_sectors.csv',
        results,
        delimiter=',',
        fmt='%s',
        header='sector_index,category',
        comments=''
    )


if __name__ == '__main__':
    sectors = create_sectors(load_data())
    clean_all_sectors(sectors)
    analyze_all_sectors(sectors)
    print('Пошук категорій секторів завершено')
