from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / 'results'

DATETIME_FORMAT = '%Y-%m-%dT%H-%M-%S'

PEP_URL = 'https://peps.python.org/'

# CSS-селекторы для страницы индекса
PEP_INDEX_LINKS_CSS = (
    'table.pep-zero-table a.pep.reference.internal::attr(href)'
)

# CSS-селекторы для страницы отдельного PEP
PEP_TITLE_CSS = 'h1.page-title::text'
PEP_STATUS_ABBR_CSS = 'dt:contains("Status") + dd abbr::text'
PEP_STATUS_TEXT_CSS = 'dt:contains("Status") + dd::text'

# Разделитель между номером и названием в заголовке PEP
PEP_TITLE_SEPARATOR = '–'

# Префикс номера в заголовке («PEP 8 – ...»)
PEP_NUMBER_PREFIX = 'PEP'

# Имя файла сводки статусов
STATUS_SUMMARY_FILENAME = 'status_summary_{timestamp}.csv'

# Заголовки и итоговая строка CSV-сводки
CSV_HEADER = ['Статус', 'Количество']
CSV_TOTAL_LABEL = 'Total'
