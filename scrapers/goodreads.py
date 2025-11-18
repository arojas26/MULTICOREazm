import random
from urllib.parse import quote_plus

from engine.models import PriceResult

USD_TO_CRC = 540.0


def scrape(book) -> PriceResult:
    """
    Goodreads realmente no vende, pero simulamos un 'precio de referencia' en CRC
    para usarlo en el motor.
    """
    title = book.title if hasattr(book, "title") else str(book.get("title"))
    base_crc = book.msrp or 20000.0

    base_usd = base_crc / USD_TO_CRC
    price_usd = round(base_usd * random.uniform(0.9, 1.2), 2)
    price_crc = round(price_usd * USD_TO_CRC, 2)

    url = f"https://www.goodreads.com/search?q={quote_plus(title)}"
    return PriceResult(
        store="Goodreads",
        price=price_crc,
        url=url,
        in_stock=True,
    )
