from typing import Callable, Dict
from engine.models import Book, PriceResult
from . import amazon, barnes_and_noble, libreria_internacional, goodreads

# Tipo de función scraper: recibe un libro y devuelve un PriceResult
ScraperFunc = Callable[[Book], PriceResult]

SCRAPERS: Dict[str, ScraperFunc] = {
    "Amazon": amazon.scrape,
    "Barnes & Noble": barnes_and_noble.scrape,
    "Librería Internacional": libreria_internacional.scrape,
    "Goodreads": goodreads.scrape,
}
