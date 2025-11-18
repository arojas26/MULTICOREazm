import random
from urllib.parse import quote_plus

from engine.models import PriceResult

USD_TO_CRC = 540.0


def scrape(book) -> PriceResult:
    """
    Genera un precio simulado para Amazon.
    Toma el msrp en CRC, lo pasa a USD para variar el precio y lo devuelve de nuevo en CRC.
    """
    title = book.title if hasattr(book, "title") else str(book.get("title"))
    base_crc = book.msrp or 20000.0

    base_usd = base_crc / USD_TO_CRC
    price_usd = round(base_usd * random.uniform(0.7, 1.1), 2)
    price_crc = round(price_usd * USD_TO_CRC, 2)

    url = f"https://www.amazon.com/s?k={quote_plus(title)}"
    return PriceResult(
        store="Amazon",
        price=price_crc,
        url=url,
        in_stock=True,
    )
