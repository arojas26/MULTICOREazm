from concurrent.futures import ProcessPoolExecutor
from typing import List
from engine.models import Book, BookScrapeResult
from engine.site_runner import scrape_all_sites_for_book
from engine.analyzers import build_result_for_book

def process_single_book(book: Book) -> BookScrapeResult:
    prices = scrape_all_sites_for_book(book)
    result = build_result_for_book(book, prices)
    return result

def run_parallel(books: List[Book]) -> List[BookScrapeResult]:
    with ProcessPoolExecutor() as executor:
        results = list(executor.map(process_single_book, books))
    return results
