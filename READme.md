Multicore Book Deals Finder

Comparador de ofertas de libros usando scraping multicore y datos reales.

Este proyecto implementa un motor de scraping concurrente que recopila datos de múltiples tiendas en línea, normaliza precios a colones costarricenses (CRC) y genera automáticamente un sitio web estático con las mejores ofertas disponibles para cada libro.

Diseñado como un ejemplo práctico de procesamiento multicore, enriquecimiento de datos y automatización con Python.

Características principales
✔ Scraping multicore

Cada tienda se procesa en paralelo para reducir tiempos de ejecución.

✔ Datos reales de Google Books

Para cada título se obtienen:

Autor

Sinopsis (traducida al español)

Portada

Rating

Categorías

Editorial y fecha de publicación

ISBN

Si Google Books no tiene portada, se usa Open Library como fallback.

✔ Normalización de precios

Los precios (simulados de forma realista) se convierten a CRC para permitir comparación justa entre tiendas como:

Amazon

Barnes & Noble

Librería Internacional

Goodreads

✔ Generación automática de página web

El motor crea un index.html responsivo con:

Cards de libros

Portadas reales

Filtros por tienda y formato

Ordenamiento (precio, nombre, descuento, rating)

Modal de detalles con sinopsis

Lista de precios por tienda

✔ Scheduler integrado

Un script (scheduler.py) actualiza periódicamente:

El scraping

La comparación de precios

La generación del HTML

🛠 Tecnologías utilizadas

Python 3

Multiprocessing

Google Books API

Open Library Covers API

HTML + CSS + JS

Deep Translator

Requests

Ejecutar el proyecto
# 1. Construir el repo de libros (usa data/titles.txt)
python build_repo_from_titles.py

# 2. Ejecutar el scraping multicore
python scrape.py

# 3. Generar la página web
python web/generate_html.py

# 4. (Opcional) Scheduler automático
python scheduler.py


El archivo generado web/index.html contiene la página final de ofertas.

📁 Estructura del proyecto
├── data/
│   ├── titles.txt
│   ├── repo.json
│   └── results.json
├── engine/
│   ├── models.py
│   ├── analyzers.py
│   ├── repo_loader.py
│   └── multiprocess_runner.py
├── scrapers/
│   ├── amazon.py
│   ├── barnes_and_noble.py
│   ├── goodreads.py
│   └── libreria_internacional.py
├── web/
│   ├── generate_html.py
│   └── index.html
├── scheduler.py
└── scrape.py