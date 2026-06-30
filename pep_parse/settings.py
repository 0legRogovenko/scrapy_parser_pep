from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

BOT_NAME = 'pep_parse'

SPIDER_PACKAGE = f'{BOT_NAME}.spiders'
SPIDER_MODULES = [SPIDER_PACKAGE]
NEWSPIDER_MODULE = SPIDER_PACKAGE

ADDONS = {}


ROBOTSTXT_OBEY = True

CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

ITEM_PIPELINES = {
    f'{BOT_NAME}.pipelines.PepParsePipeline': 300,
}

RESULTS_DIR_NAME = 'results'
RESULTS_DIR = BASE_DIR / RESULTS_DIR_NAME

FEEDS = {
    f'{RESULTS_DIR_NAME}/pep_%(time)s.csv': {
        'format': 'csv',
        'fields': ['number', 'name', 'status'],
    },
}

FEED_EXPORT_ENCODING = 'utf-8'
