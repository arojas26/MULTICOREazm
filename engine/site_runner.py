from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List
from engine.models import Book, PriceResult
from scrapers.utils import SCRAPERS

def scrape_all_sites_for_book(book: Book) -> List[PriceResult]:
    results: List[PriceResult] = []

    with ThreadPoolExecutor(max_workers=len(SCRAPERS)) as executor:
        future_to_store = {
            executor.submit(scraper_func, book): store_name
            for store_name, scraper_func in SCRAPERS.items()
        }

        for future in as_completed(future_to_store):
            store_name = future_to_store[future]
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                print(f"[WARN] Error al scrapear {store_name} para '{book.title}': {e}")

    return results
