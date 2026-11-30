import numpy as np
from data_service import *
from cleaner import clean_all_sectors


def analyze_sector(sector: np.ndarray, sector_number: int):
    min_temperature = np.nanmin(sector)
    max_temperature = np.nanmax(sector)
    mean_temperature = np.nanmean(sector)
    median_temperature = np.nanmedian(sector)
    temperature_range = max_temperature - min_temperature

    return (sector_number, min_temperature, max_temperature,
            mean_temperature, median_temperature, temperature_range)


def process_data_sectors(all_sectors: np.ndarray) -> None:
    results = []

    for row in range(all_sectors.shape[0]):
        for col in range(all_sectors.shape[1]):
            sector = all_sectors[row, col]
            sector_index = row * all_sectors.shape[1] + col
            result = analyze_sector(sector, sector_index)
            results.append(result)

    np.savetxt(
        RESULTS_DIR / 'sensors_analysis.csv',
        results,
        delimiter=',',
        fmt=['%d', '%.2f', '%.2f', '%.2f', '%.2f', '%.2f'],
        header='sector_index,min_temperature,max_temperature,mean_temperature,median_temperature,temperature_range',
        comments=''
    )


if __name__ == '__main__':
    sectors = create_sectors(load_data())
    clean_all_sectors(sectors)
    process_data_sectors(sectors)
    print('Аналіз температур секторів завершено')
