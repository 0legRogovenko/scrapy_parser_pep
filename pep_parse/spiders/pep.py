import scrapy

from pep_parse.items import PepParseItem

# CSS-селектор ссылок на отдельные PEP в сводном индексе
INDEX_LINKS_CSS = 'table.pep-zero-table a.pep.reference.internal::attr(href)'

# CSS-селекторы для страницы отдельного PEP
TITLE_CSS = 'h1.page-title::text'
STATUS_ABBR_CSS = 'dt:contains("Status") + dd abbr::text'
STATUS_TEXT_CSS = 'dt:contains("Status") + dd::text'

# Разделитель между номером и названием в заголовке («PEP 8 – Style ...»)
TITLE_SEPARATOR = '–'
NUMBER_PREFIX = 'PEP'


class PepSpider(scrapy.Spider):
    """Паук для сбора данных о документах PEP с peps.python.org."""

    name = 'pep'
    allowed_domains = ['peps.python.org']
    start_urls = [f'https://{domain}/' for domain in allowed_domains]

    def parse(self, response):
        """Собирает ссылки на отдельные документы PEP из сводного индекса."""
        for link in response.css(INDEX_LINKS_CSS):
            yield response.follow(link.get(), callback=self.parse_pep)

    def parse_pep(self, response):
        """Парсит страницу PEP и формирует Item с номером, названием, статусом.
        """
        title = response.css(TITLE_CSS).get('').strip()
        number = title.split(TITLE_SEPARATOR)[0].replace(
            NUMBER_PREFIX, '',
        ).strip()
        # Статус может быть обёрнут в <abbr> или лежать текстом напрямую
        status = response.css(STATUS_ABBR_CSS).get()
        if status is None:
            status = response.css(STATUS_TEXT_CSS).get('')
        yield PepParseItem(
            number=number,
            name=title,
            status=status.strip(),
        )
