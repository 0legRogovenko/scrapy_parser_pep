import csv
import datetime as dt
from collections import Counter

from pep_parse.constants import (CSV_HEADER, CSV_TOTAL_LABEL, DATETIME_FORMAT,
                                 RESULTS_DIR, STATUS_SUMMARY_FILENAME)


class PepParsePipeline:
    """Pipeline для подсчёта статусов PEP и сохранения сводки в CSV."""

    def open_spider(self, spider):
        """Инициализирует счётчик статусов при старте паука."""
        self.status_counts = Counter()

    def process_item(self, item, spider):
        """Учитывает статус каждого обработанного PEP."""
        self.status_counts[item['status']] += 1
        return item

    def close_spider(self, spider):
        """Сохраняет сводку по статусам в CSV-файл при завершении паука."""
        RESULTS_DIR.mkdir(exist_ok=True)
        timestamp = dt.datetime.now().strftime(DATETIME_FORMAT)
        filename = RESULTS_DIR / STATUS_SUMMARY_FILENAME.format(
            timestamp=timestamp,
        )
        total = sum(self.status_counts.values())
        with open(filename, 'w', encoding='utf-8', newline='') as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(CSV_HEADER)
            writer.writerows(self.status_counts.most_common())
            writer.writerow([CSV_TOTAL_LABEL, total])
