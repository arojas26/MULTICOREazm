import json
import time
from pathlib import Path

import requests
from deep_translator import GoogleTranslator

TITLES_PATH = Path("data/titles.txt")
REPO_PATH = Path("data/repo.json")

# Tipo de cambio usado para normalizar a colones
USD_TO_CRC = 540.0


def translate_to_spanish(text: str) -> str:
    try:
        return GoogleTranslator(source="auto", target="es").translate(text)
    except Exception:
        print("   ⚠ No se pudo traducir la descripción, se deja en idioma original.")
        return text


def search_google_books_by_title(title: str):
    """Consulta Google Books por título y devuelve (volumeInfo, saleInfo) o None."""
    url = "https://www.googleapis.com/books/v1/volumes"
    params = {"q": f"intitle:{title}", "maxResults": 1}
    try:
        r = requests.get(url, params=params, timeout=10)
    except Exception as e:
        print(f"   ❌ Error de red buscando '{title}': {e}")
        return None

    if r.status_code != 200:
        print(f"   ❌ Error HTTP {r.status_code} para '{title}'")
        return None

    data = r.json()
    items = data.get("items")
    if not items:
        print(f"   ⚠ Sin resultados para '{title}'")
        return None

    info = items[0].get("volumeInfo", {})
    sale = items[0].get("saleInfo", {})
    return info, sale


def build_book_entry(title: str) -> dict:
    print(f"🔍 Buscando datos para: {title}")
    search_result = search_google_books_by_title(title)
    if not search_result:
        info, sale = {}, {}
    else:
        info, sale = search_result

    # Título y autor
    api_title = info.get("title") or title
    authors = info.get("authors") or []
    author = authors[0] if authors else "Autor desconocido"

    # ISBN (preferimos ISBN_13)
    isbn = None
    for ident in info.get("industryIdentifiers", []):
        if ident.get("type") == "ISBN_13":
            isbn = ident.get("identifier")
            break
    if not isbn and info.get("industryIdentifiers"):
        isbn = info["industryIdentifiers"][0].get("identifier")

    # Descripción
    description = info.get("description") or ""
    if description:
        print("   → Traduciendo descripción al español...")
        description = translate_to_spanish(description)

    # Rating
    rating = info.get("averageRating")
    ratings_count = info.get("ratingsCount")

    # Categorías
    categories = info.get("categories")

    # Editorial y fecha
    publisher = info.get("publisher")
    published_date = info.get("publishedDate")

    # Imagen (Google Books primero)
    image_links = info.get("imageLinks") or {}
    image_url = (
        image_links.get("thumbnail")
        or image_links.get("smallThumbnail")
        or image_links.get("small")
        or image_links.get("medium")
        or image_links.get("large")
    )

    # Fallback: si NO hubo imagen de Google Books, probamos Open Library por ISBN
    if not image_url and isbn:
        image_url = f"https://covers.openlibrary.org/b/isbn/{isbn}-L.jpg"
        print(f"   → Usando portada de Open Library: {image_url}")

    # MSRP (precio sugerido) -> normalizado a CRC
    msrp = None
    list_price = sale.get("listPrice") or sale.get("retailPrice")
    if list_price and isinstance(list_price, dict):
        amount = float(list_price.get("amount", 0)) or None
        if amount is not None:
            currency = list_price.get("currencyCode", "USD")
            if currency == "USD":
                msrp = round(amount * USD_TO_CRC, 2)
            else:
                msrp = round(amount, 2)

    # Formatos: por simplicidad asumimos ambos
    formats = ["digital", "fisico"]

    book_entry = {
        "title": api_title,
        "author": author,
        "msrp": msrp,
        "formats": formats,
        "isbn": isbn,
        "image_url": image_url,
        "description": description,
    }

    if rating is not None:
        book_entry["rating"] = float(rating)
    if ratings_count is not None:
        book_entry["ratings_count"] = ratings_count
    if categories:
        book_entry["categories"] = categories
    if publisher:
        book_entry["publisher"] = publisher
    if published_date:
        book_entry["publishedDate"] = published_date

    print(f"   ✔ Libro construido: {api_title} ({author})")
    return book_entry


def main():
    if not TITLES_PATH.exists():
        print(f"❌ No se encontró {TITLES_PATH}. Crea data/titles.txt con un título por línea.")
        return

    with TITLES_PATH.open("r", encoding="utf-8") as f:
        titles = [line.strip() for line in f if line.strip()]

    if not titles:
        print("❌ data/titles.txt está vacío.")
        return

    print(f"=== Construyendo repo.json para {len(titles)} títulos ===")

    books = []
    for i, title in enumerate(titles, start=1):
        print(f"\n[{i}/{len(titles)}]")
        book_entry = build_book_entry(title)
        books.append(book_entry)
        # pequeña pausa para no abusar de la API
        time.sleep(0.5)

    REPO_PATH.parent.mkdir(parents=True, exist_ok=True)
    with REPO_PATH.open("w", encoding="utf-8") as f:
        json.dump(books, f, indent=2, ensure_ascii=False)

    print(f"\n✨ Listo. Se generó {REPO_PATH} con {len(books)} libros.")


if __name__ == "__main__":
    main()
