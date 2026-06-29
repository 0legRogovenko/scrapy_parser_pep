import scrapy

from pep_parse.constants import (PEP_INDEX_LINKS_CSS, PEP_NUMBER_PREFIX,
                                 PEP_STATUS_ABBR_CSS, PEP_STATUS_TEXT_CSS,
                                 PEP_TITLE_CSS, PEP_TITLE_SEPARATOR, PEP_URL)
from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    """Паук для сбора данных о документах PEP с peps.python.org."""

    name = 'pep'
    allowed_domains = ['peps.python.org']
    start_urls = [PEP_URL]

    def parse(self, response):
        """Собирает ссылки на отдельные документы PEP из сводного индекса."""
        for link in response.css(PEP_INDEX_LINKS_CSS):
            yield response.follow(link.get(), callback=self.parse_pep)

    def parse_pep(self, response):
        """Парсит страницу PEP и формирует Item с номером, названием, статусом.
        """
        title = response.css(PEP_TITLE_CSS).get('').strip()
        number = title.split(PEP_TITLE_SEPARATOR)[0].replace(
            PEP_NUMBER_PREFIX, ''
        ).strip()
        # Статус может быть обёрнут в <abbr> или лежать текстом напрямую
        status = response.css(PEP_STATUS_ABBR_CSS).get()
        if status is None:
            status = response.css(PEP_STATUS_TEXT_CSS).get('')
        yield PepParseItem(
            number=number,
            name=title,
            status=status.strip(),
        )
