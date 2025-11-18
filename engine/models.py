from dataclasses import dataclass
from typing import Optional, List, Dict, Any


@dataclass
class Book:
    title: str
    author: str
    msrp: Optional[float] = None
    formats: Optional[List[str]] = None
    platforms: Optional[List[str]] = None
    image_url: Optional[str] = None
    isbn: Optional[str] = None
    description: Optional[str] = None
    rating: Optional[float] = None
    ratings_count: Optional[int] = None
    categories: Optional[List[str]] = None
    publisher: Optional[str] = None
    publishedDate: Optional[str] = None


@dataclass
class PriceResult:
    store: str
    price: Optional[float]
    url: str
    in_stock: bool


@dataclass
class BookScrapeResult:
    title: str
    author: str
    best_price: Optional[float]
    msrp: Optional[float]
    discount_percentage: Optional[float]
    prices: List[PriceResult]

    # Campos extra que pasan al HTML
    rating: Optional[float] = None
    description: Optional[str] = None
    formats: Optional[List[str]] = None
    image_url: Optional[str] = None
    ratings_count: Optional[int] = None
    categories: Optional[List[str]] = None
    publisher: Optional[str] = None
    publishedDate: Optional[str] = None
