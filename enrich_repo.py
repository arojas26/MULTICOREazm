import json
import requests
from pathlib import Path
from deep_translator import GoogleTranslator

REPO_PATH = Path("data/repo.json")

def search_google_books(isbn: str):
    url = f"https://www.googleapis.com/books/v1/volumes?q=isbn:{isbn}"
    r = requests.get(url, timeout=10)

    if r.status_code != 200:
        print(f"❌ Error consultando Google Books para ISBN {isbn}")
        return None

    data = r.json()

    if "items" not in data:
        print(f"⚠ No se encontraron resultados para ISBN {isbn}")
        return None

    return data["items"][0]["volumeInfo"]


def translate_to_spanish(text: str) -> str:
    try:
        translated = GoogleTranslator(source="auto", target="es").translate(text)
        return translated
    except Exception:
        print("⚠ No se pudo traducir la descripción, se deja en inglés.")
        return text


def enrich_book(book: dict):
    isbn = book.get("isbn")
    if not isbn:
        print(f"⚠ El libro '{book['title']}' no tiene ISBN, omitido.")
        return book

    print(f"🔍 Consultando Google Books: {book['title']} ({isbn})")

    info = search_google_books(isbn)
    if not info:
        return book

    # Descripción
    desc = info.get("description")
    if desc:
        print("   → Traduciendo descripción al español...")
        book["description"] = translate_to_spanish(desc)

    # Rating
    rating = info.get("averageRating")
    if rating:
        book["rating"] = float(rating)

    # Conteo de ratings
    ratings_count = info.get("ratingsCount")
    if ratings_count:
        book["ratings_count"] = ratings_count

    # Categorías
    categories = info.get("categories")
    if categories:
        book["categories"] = categories

    # Editorial y fecha
    if info.get("publisher"):
        book["publisher"] = info["publisher"]
    if info.get("publishedDate"):
        book["publishedDate"] = info["publishedDate"]

    # Imagen real
    if "imageLinks" in info and "thumbnail" in info["imageLinks"]:
        book["image_url"] = info["imageLinks"]["thumbnail"]

    print(f"   ✔ Información enriquecida para: {book['title']}")

    return book


def main():
    print("=== Enriqueciendo repo con Google Books + Traducción ===")

    with open(REPO_PATH, "r", encoding="utf-8") as f:
        books = json.load(f)

    enriched = []

    for b in books:
        enriched.append(enrich_book(b))

    with open(REPO_PATH, "w", encoding="utf-8") as f:
        json.dump(enriched, f, indent=2, ensure_ascii=False)

    print("\n✨ Listo! Repo enriquecido y traducido al español.\n")


if __name__ == "__main__":
    main()
