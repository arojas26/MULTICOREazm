import json
from typing import List
from engine.models import Book


def load_repo(path: str) -> List[Book]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    books = []
    for item in data:
        books.append(Book(
            title=item["title"],
            author=item.get("author"),
            msrp=item.get("msrp"),
            formats=item.get("formats"),
            platforms=item.get("platforms"),
            image_url=item.get("image_url"),
            isbn=item.get("isbn"),
            description=item.get("description"),
            rating=item.get("rating"),  # 👈 NUEVO
        ))

    return books
