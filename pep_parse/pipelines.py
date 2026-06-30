import csv
import datetime as dt
from collections import defaultdict

from pep_parse.settings import RESULTS_DIR

DATETIME_FORMAT = '%Y-%m-%dT%H-%M-%S'
STATUS_SUMMARY_FILENAME = 'status_summary_{timestamp}.csv'

CSV_HEADER = ('Статус', 'Количество')
# Слово "Total" в подвале файла задано требованиями ТЗ дословно,
# поэтому не переводится на русский в отличие от шапки.
CSV_TOTAL_LABEL = 'Total'


class PepParsePipeline:
    """Pipeline для подсчёта статусов PEP и сохранения сводки в CSV."""

    def open_spider(self, spider):
        """Готовит директорию results/ и счётчик статусов перед запуском."""
        RESULTS_DIR.mkdir(exist_ok=True)
        self.status_counts = defaultdict(int)

    def process_item(self, item, spider):
        """Учитывает статус каждого обработанного PEP."""
        self.status_counts[item['status']] += 1
        return item

    def close_spider(self, spider):
        """Сохраняет сводку по статусам в CSV-файл при завершении паука."""
        rows = sorted(
            self.status_counts.items(), key=lambda row: row[1], reverse=True,
        )
        path = RESULTS_DIR / STATUS_SUMMARY_FILENAME.format(
            timestamp=dt.datetime.now().strftime(DATETIME_FORMAT),
        )
        with open(path, 'w', encoding='utf-8', newline='') as csv_file:
            csv.writer(csv_file, dialect=csv.unix_dialect).writerows((
                CSV_HEADER,
                *rows,
                (CSV_TOTAL_LABEL, sum(self.status_counts.values())),
            ))
