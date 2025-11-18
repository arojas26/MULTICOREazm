import random
from urllib.parse import quote_plus

from engine.models import PriceResult


def scrape(book) -> PriceResult:
    """
    Librería Internacional: trabajamos directamente en colones.
    """
    title = book.title if hasattr(book, "title") else str(book.get("title"))
    base_crc = book.msrp or 20000.0

    price_crc = round(base_crc * random.uniform(0.8, 1.05), 2)

    url = f"https://libreriainternacional.com/catalogsearch/result/?q={quote_plus(title)}"
    return PriceResult(
        store="Librería Internacional",
        price=price_crc,
        url=url,
        in_stock=True,
    )
