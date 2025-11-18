import json
from dataclasses import asdict

from engine.repo_loader import load_repo
from engine.multiprocess_runner import run_parallel


def main():
    books = load_repo("data/repo.json")
    print(f"Se cargaron {len(books)} libros del repo.\n")

    results = run_parallel(books)

    print("=== RESULTADOS EN CONSOLA ===")
    for r in results:
        print(f"\n📚 {r.title} ({r.author})")
        if r.best_price is not None:
            print(f"   Mejor precio: {r.best_price}")
        else:
            print("   No se encontraron precios válidos.")

        if r.discount_percentage is not None:
            print(f"   Descuento: {r.discount_percentage}%")

        print("   Detalle por tienda:")
        for p in r.prices:
            print(f"     - {p.store}: {p.price} ({p.url})")

    # 👉 Guardar resultados en JSON
    results_dicts = [asdict(r) for r in results]
    with open("data/results.json", "w", encoding="utf-8") as f:
        json.dump(results_dicts, f, ensure_ascii=False, indent=2)

    print("\n✅ Resultados guardados en data/results.json")


if __name__ == "__main__":
    main()
