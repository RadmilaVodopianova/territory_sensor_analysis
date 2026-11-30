import numpy as np
from data_service import *


def analyze_problems(all_sectors):
    results = []

    for row in range(all_sectors.shape[0]):
        for col in range(all_sectors.shape[1]):
            sector = all_sectors[row, col]
            median = np.nanmedian(sector)

            nan_count = np.isnan(sector).sum()
            too_low_count = ((sector < median - 10)
                             & ~np.isnan(sector)).sum()
            too_high_count = ((sector > median + 10)
                              & ~np.isnan(sector)).sum()
            invalid_count = nan_count + too_low_count + too_high_count
            sector_index = row * all_sectors.shape[1] + col

            results.append((sector_index, nan_count, too_low_count,
                            too_high_count, invalid_count))

    np.savetxt(
        RESULTS_DIR / 'sensors_problems.csv',
        results,
        delimiter=',',
        fmt='%d',
        header='sector_index,nan_count,too_low_count,too_high_count,invalid_count',
        comments=''
    )


if __name__ == '__main__':
    sectors = create_sectors(load_data())
    analyze_problems(sectors)
    print('Аналіз проблем датчиків завершено')
