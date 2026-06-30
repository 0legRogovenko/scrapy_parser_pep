# Парсер документов PEP (Scrapy)

Асинхронный парсер документов [PEP](https://peps.python.org/)
(Python Enhancement Proposals), реализованный на базе фреймворка
[Scrapy](https://scrapy.org/).

## Возможности

- Обходит сводный индекс PEP на сайте `peps.python.org` и переходит
  на страницу каждого документа.
- Собирает номер, название и статус каждого PEP.
- Сохраняет список всех PEP в CSV-файл `pep_<дата_время>.csv`
  через механизм Scrapy Feeds.
- Формирует сводную статистику по статусам в файл
  `status_summary_<дата_время>.csv` через Pipeline (включая строку `Total`).
- Оба файла сохраняются в директорию `results/` в корне проекта.

## Технологии

- Python 3, Scrapy
- CSS-селекторы для парсинга
- pytest, flake8

## Структура проекта

```
scrapy_parser_pep/
├── pep_parse/
│   ├── spiders/
│   │   └── pep.py       # паук: сбор ссылок и парсинг страниц PEP
│   ├── items.py         # модель данных PepParseItem
│   ├── pipelines.py     # подсчёт статусов и запись status_summary CSV
│   └── settings.py      # настройки Scrapy (FEEDS, ITEM_PIPELINES и др.)
├── results/             # сюда сохраняются CSV-файлы с результатами
├── tests/               # тесты проекта
├── .flake8
├── pytest.ini
├── scrapy.cfg
└── requirements.txt
```

## Установка и запуск

Клонировать репозиторий и перейти в него:

```bash
git clone https://github.com/0legRogovenko/scrapy_parser_pep.git
cd scrapy_parser_pep
```

Создать и активировать виртуальное окружение:

```bash
python3 -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate       # Windows
```

Установить зависимости:

```bash
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```

Запустить парсер:

```bash
scrapy crawl pep
```

Результаты появятся в директории `results/`.

## Тестирование

```bash
pytest
flake8 pep_parse/
```

## Автор

Олег Роговенко — [GitHub](https://github.com/0legRogovenko) ·
[080806oleg@gmail.com](mailto:080806oleg@gmail.com)
