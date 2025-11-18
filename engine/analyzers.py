from typing import List, Optional

from engine.models import Book, PriceResult, BookScrapeResult


def build_result_for_book(book: Book, prices: List[PriceResult]) -> BookScrapeResult:
    """
    Construye el resultado final para un libro:
    - mejor precio entre las tiendas
    - % de descuento respecto al msrp
    - pasa campos extra (rating, descripción, formatos, imagen, etc.)
    """
    numeric_prices = [p.price for p in prices if p.price is not None]
    best_price: Optional[float] = min(numeric_prices) if numeric_prices else None

    discount_percentage: Optional[float] = None
    if book.msrp is not None and best_price is not None:
        discount_percentage = round((1 - best_price / book.msrp) * 100, 2)

    return BookScrapeResult(
        title=book.title,
        author=book.author,
        best_price=best_price,
        msrp=book.msrp,
        discount_percentage=discount_percentage,
        prices=prices,

        # Campos extras que vienen del repo
        rating=book.rating,
        description=book.description,
        formats=book.formats,
        image_url=book.image_url,
        ratings_count=book.ratings_count,
        categories=book.categories,
        publisher=book.publisher,
        publishedDate=book.publishedDate,
    )
