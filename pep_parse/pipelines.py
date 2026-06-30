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

    @classmethod
    def from_crawler(cls, crawler):
        """Создаёт директорию results/ один раз при инициализации pipeline."""
        RESULTS_DIR.mkdir(exist_ok=True)
        return cls()

    def open_spider(self, spider):
        """Инициализирует счётчик статусов при старте паука."""
        self.status_counts = defaultdict(int)

    def process_item(self, item, spider):
        """Учитывает статус каждого обработанного PEP."""
        self.status_counts[item['status']] += 1
        return item

    def close_spider(self, spider):
        """Сохраняет сводку по статусам в CSV-файл при завершении паука."""
        path = RESULTS_DIR / STATUS_SUMMARY_FILENAME.format(
            timestamp=dt.datetime.now().strftime(DATETIME_FORMAT),
        )
        with open(path, 'w', encoding='utf-8', newline='') as csv_file:
            csv.writer(csv_file, dialect=csv.unix_dialect).writerows((
                CSV_HEADER,
                *self.status_counts.items(),
                (CSV_TOTAL_LABEL, sum(self.status_counts.values())),
            ))
