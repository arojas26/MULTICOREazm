import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS_PATH = ROOT / "data" / "results.json"
OUTPUT_PATH = Path(__file__).resolve().parent / "index.html"


def load_results():
    with open(RESULTS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def render_card(book: dict) -> str:
    title = book["title"]
    author = book["author"]
    best_price = book.get("best_price")
    msrp = book.get("msrp")
    discount = book.get("discount_percentage")
    rating = book.get("rating")
    image = book.get("image_url") or "assets/default_cover.jpg"
    formats = book.get("formats") or []
    formats_attr = ",".join(formats)
    description = book.get("description") or ""
    description_safe = description.replace('"', "&quot;")

    stores = sorted({p["store"] for p in book["prices"]})
    stores_attr = ",".join(stores)

    main_url = ""
    if book["prices"]:
        main_url = book["prices"][0]["url"]

    prices_html = ""
    for p in book["prices"]:
        price_val = p.get("price")
        if price_val is None:
            price_text = "No disponible"
        else:
            price_text = f"₡{price_val:,.2f}"
        prices_html += f"""
          <li>
            <strong>{p["store"]}</strong>: {price_text} —
            <a href="{p["url"]}" target="_blank">Ver en sitio</a>
          </li>
        """

    best_price_text = "No disponible"
    best_price_attr = ""
    if best_price is not None:
        best_price_text = f"₡{best_price:,.2f}"
        best_price_attr = f"{best_price:.2f}"

    msrp_html = ""
    msrp_attr = ""
    if msrp is not None:
        msrp_html = f'<span class="old-price">₡{msrp:,.2f}</span>'
        msrp_attr = f"{msrp:.2f}"

    discount_html = ""
    discount_attr = ""
    if discount is not None:
        discount_html = f'<span class="discount">-{discount:.2f}%</span>'
        discount_attr = f"{discount:.2f}"

    rating_attr = ""
    rating_html = ""
    if rating is not None:
        rating_attr = f"{rating:.2f}"
        rating_html = f'<span class="rating-score">⭐ {rating:.2f} / 5</span>'

    return f"""
      <article class="card"
               data-title="{title}"
               data-author="{author}"
               data-best-price="{best_price_attr}"
               data-msrp="{msrp_attr}"
               data-discount="{discount_attr}"
               data-rating="{rating_attr}"
               data-formats="{formats_attr}"
               data-stores="{stores_attr}"
               data-description="{description_safe}"
               data-image="{image}">
        
        <img src="{image}"
             alt="{title}"
             class="cover"
             loading="lazy"
             onerror="this.onerror=null; this.src='assets/default_cover.jpg';">

        <div class="card-header">
          <h2 class="card-title">{title}</h2>
          <p class="card-author">{author}</p>
          <div class="rating-row">{rating_html}</div>
        </div>
        <div class="card-body">
          <div class="price-row">
            <span class="best-price">{best_price_text}</span>
            {msrp_html}
            {discount_html}
          </div>
          <p class="card-note">
            Mejor precio encontrado entre las tiendas consultadas.
          </p>
          <details class="card-details">
            <summary>Ver detalle de precios</summary>
            <ul>
              {prices_html}
            </ul>
          </details>
        </div>
        <div class="card-footer">
          <button type="button" class="btn-secondary detail-btn">Ver detalle</button>
          <a href="{main_url}" target="_blank" class="btn">Ir al sitio</a>
        </div>
      </article>
    """


def generate_html():
    results = load_results()
    cards_html = "\n".join(render_card(b) for b in results)

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <title>Ofertas de Libros - Multicore</title>
  <style>
    body {{
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: #0f172a;
      color: #e5e7eb;
      margin: 0;
      padding: 0;
    }}
    header {{
      padding: 1.5rem 2rem 1rem;
      background: #111827;
      border-bottom: 1px solid #1f2937;
    }}
    header h1 {{
      margin: 0;
      font-size: 1.75rem;
    }}
    header p {{
      margin: 0.25rem 0 0;
      font-size: 0.9rem;
    }}
    .header-note {{
      margin-top: 0.3rem;
      font-size: 0.8rem;
      color: #9ca3af;
    }}
    .toolbar {{
      margin-top: 1rem;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 0.75rem;
      font-size: 0.9rem;
    }}
    .toolbar label {{
      color: #d1d5db;
    }}
    .toolbar select {{
      background: #111827;
      color: #e5e7eb;
      border-radius: 999px;
      border: 1px solid #4b5563;
      padding: 0.3rem 0.8rem;
      font-size: 0.9rem;
    }}
    .checkbox-inline {{
      display: inline-flex;
      align-items: center;
      gap: 0.25rem;
    }}
    .checkbox-inline input {{
      accent-color: #2563eb;
    }}
    main {{
      max-width: 1200px;
      margin: 2rem auto;
      padding: 0 1rem 2rem;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 1.25rem;
    }}
    @media (min-width: 1200px) {{
      .grid {{
        grid-template-columns: repeat(4, 1fr);
      }}
    }}
    .card {{
      background: #111827;
      border-radius: 0.75rem;
      padding: 0.9rem 1.0rem;
      border: 1px solid #1f2937;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      box-shadow: 0 10px 20px rgba(0,0,0,0.4);
    }}
    .card-title {{
      font-size: 0.98rem;
      margin: 0 0 0.15rem;
      color: #f9fafb;
    }}
    .card-author {{
      margin: 0;
      font-size: 0.85rem;
      color: #9ca3af;
    }}
    .rating-row {{
      margin-top: 0.15rem;
      font-size: 0.8rem;
      color: #facc15;
    }}
    .rating-score {{
      background: rgba(234,179,8,0.1);
      padding: 0.15rem 0.45rem;
      border-radius: 999px;
      border: 1px solid rgba(234,179,8,0.4);
    }}
    .cover {{
      width: 100%;
      height: 240px;
      object-fit: cover;
      border-radius: 0.5rem;
      margin-bottom: 0.5rem;
      background: #1f2937;
    }}
    .price-row {{
      display: flex;
      flex-wrap: wrap;
      align-items: baseline;
      gap: 0.4rem;
      margin: 0.5rem 0;
    }}
    .best-price {{
      font-size: 1.05rem;
      font-weight: 700;
      color: #22c55e;
    }}
    .old-price {{
      text-decoration: line-through;
      color: #6b7280;
      font-size: 0.8rem;
    }}
    .discount {{
      background: #b91c1c;
      padding: 0.1rem 0.4rem;
      border-radius: 999px;
      font-size: 0.75rem;
    }}
    .card-note {{
      font-size: 0.78rem;
      color: #9ca3af;
      margin: 0;
    }}
    details {{
      margin-top: 0.5rem;
      font-size: 0.8rem;
    }}
    details summary {{
      cursor: pointer;
      color: #60a5fa;
    }}
    details ul {{
      margin-top: 0.4rem;
      padding-left: 1.1rem;
    }}
    a {{
      color: #60a5fa;
    }}
    .card-footer {{
      margin-top: 0.7rem;
      display: flex;
      justify-content: space-between;
      gap: 0.4rem;
    }}
    .btn, .btn-secondary {{
      display: inline-block;
      padding: 0.35rem 0.8rem;
      border-radius: 999px;
      text-decoration: none;
      font-size: 0.8rem;
      text-align: center;
      cursor: pointer;
    }}
    .btn {{
      background: #2563eb;
      color: white;
      border: none;
    }}
    .btn:hover {{
      background: #1d4ed8;
    }}
    .btn-secondary {{
      background: transparent;
      color: #e5e7eb;
      border: 1px solid #4b5563;
    }}
    .btn-secondary:hover {{
      border-color: #60a5fa;
    }}

    /* Modal detalle */
    .modal.hidden {{
      display: none;
    }}
    .modal {{
      position: fixed;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      z-index: 50;
    }}
    .modal-backdrop {{
      position: absolute;
      inset: 0;
      background: rgba(0,0,0,0.6);
    }}
    .modal-dialog {{
      position: relative;
      background: #020617;
      border-radius: 0.75rem;
      border: 1px solid #1f2937;
      max-width: 800px;
      width: 90%;
      max-height: 90vh;
      padding: 1.5rem;
      display: flex;
      gap: 1.5rem;
      z-index: 60;
      overflow: auto;
    }}
    .modal-left {{
      flex: 1;
      min-width: 0;
    }}
    .modal-right {{
      flex: 1;
      min-width: 0;
      display: flex;
      flex-direction: column;
      gap: 0.75rem;
    }}
    .modal-cover {{
      width: 100%;
      border-radius: 0.75rem;
      object-fit: cover;
      max-height: 400px;
      background: #020617;
    }}
    .modal-title {{
      font-size: 1.4rem;
      margin: 0;
    }}
    .modal-author {{
      margin: 0.25rem 0 0.25rem;
      color: #9ca3af;
    }}
    .modal-description {{
      font-size: 0.95rem;
      color: #e5e7eb;
    }}
    .modal-prices {{
      font-size: 0.9rem;
    }}
    .chips {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
      margin-top: 0.25rem;
    }}
    .chip {{
      padding: 0.15rem 0.6rem;
      border-radius: 999px;
      border: 1px solid #4b5563;
      font-size: 0.8rem;
      color: #e5e7eb;
    }}
    .modal-close {{
      position: absolute;
      top: 0.75rem;
      right: 0.75rem;
      background: transparent;
      border: none;
      color: #9ca3af;
      font-size: 1.2rem;
      cursor: pointer;
    }}
    .modal-close:hover {{
      color: #e5e7eb;
    }}
    .modal-rating {{
      font-size: 0.9rem;
      color: #facc15;
    }}
    @media (max-width: 700px) {{
      .modal-dialog {{
        flex-direction: column;
      }}
    }}
  </style>
</head>
<body>
  <header>
    <h1>OFERTAS DE LIBROS</h1>
    <p class="header-note">
      Todos los montos han sido normalizados a <strong>colones costarricenses (CRC)</strong>
      para poder compararlos entre tiendas.
    </p>

    <div class="toolbar">
      <label for="sort-select">Ordenar por:</label>
      <select id="sort-select">
        <option value="title-asc">Nombre (A-Z)</option>
        <option value="title-desc">Nombre (Z-A)</option>
        <option value="price-asc">Precio más bajo</option>
        <option value="price-desc">Precio más alto</option>
        <option value="discount-desc">Mayor descuento</option>
        <option value="discount-asc">Menor descuento</option>
        <option value="rating-desc">Mejor puntuación</option>
        <option value="rating-asc">Peor puntuación</option>
      </select>

      <label for="format-filter">Formato:</label>
      <select id="format-filter">
        <option value="all">Todos</option>
        <option value="fisico">Físico</option>
        <option value="digital">Digital</option>
      </select>

      <label for="store-filter">Tienda:</label>
      <select id="store-filter">
        <option value="all">Todas</option>
        <option value="Amazon">Amazon</option>
        <option value="Barnes & Noble">Barnes & Noble</option>
        <option value="Librería Internacional">Librería Internacional</option>
        <option value="Goodreads">Goodreads</option>
      </select>

      <label class="checkbox-inline">
        <input type="checkbox" id="offer-only" />
        Solo en oferta
      </label>
    </div>
  </header>

  <main>
    <section class="grid" id="cards-grid">
      {cards_html}
    </section>
  </main>

  <!-- Modal detalle -->
  <div id="detail-modal" class="modal hidden">
    <div class="modal-backdrop"></div>
    <div class="modal-dialog">
      <button class="modal-close" id="detail-close" title="Cerrar">&times;</button>
      <div class="modal-left">
        <img id="detail-image" class="modal-cover" src="" alt="Portada" />
      </div>
      <div class="modal-right">
        <div>
          <h2 id="detail-title" class="modal-title"></h2>
          <p id="detail-author" class="modal-author"></p>
          <p id="detail-rating" class="modal-rating"></p>
        </div>
        <p id="detail-description" class="modal-description"></p>
        <div class="modal-prices">
          <strong>Resumen de precios:</strong>
          <p id="detail-price-summary"></p>
          <ul id="detail-prices-list"></ul>
        </div>
        <div>
          <strong>Formatos:</strong>
          <div id="detail-formats" class="chips"></div>
        </div>
      </div>
    </div>
  </div>

  <script>
    (function() {{
      const select = document.getElementById('sort-select');
      const formatFilter = document.getElementById('format-filter');
      const storeFilter = document.getElementById('store-filter');
      const offerOnly = document.getElementById('offer-only');
      const grid = document.getElementById('cards-grid');

      const modal = document.getElementById('detail-modal');
      const modalImg = document.getElementById('detail-image');
      const modalTitle = document.getElementById('detail-title');
      const modalAuthor = document.getElementById('detail-author');
      const modalDesc = document.getElementById('detail-description');
      const modalRating = document.getElementById('detail-rating');
      const modalPriceSummary = document.getElementById('detail-price-summary');
      const modalPricesList = document.getElementById('detail-prices-list');
      const modalFormats = document.getElementById('detail-formats');
      const modalClose = document.getElementById('detail-close');
      const modalBackdrop = modal.querySelector('.modal-backdrop');

      function getNumberAttr(el, attr) {{
        const value = el.getAttribute(attr);
        if (!value) return null;
        const n = Number(value);
        return isNaN(n) ? null : n;
      }}

      function applyFilters() {{
        const formatVal = formatFilter.value;
        const storeVal = storeFilter.value;
        const offer = offerOnly.checked;

        const cards = Array.from(grid.children);

        cards.forEach(card => {{
          const formatsStr = card.getAttribute('data-formats') || '';
          const storesStr = card.getAttribute('data-stores') || '';
          const discount = getNumberAttr(card, 'data-discount') || 0;

          let visible = true;

          if (formatVal !== 'all') {{
            const formats = formatsStr.split(',').filter(Boolean);
            visible = visible && formats.includes(formatVal);
          }}

          if (storeVal !== 'all') {{
            const stores = storesStr.split(',').filter(Boolean);
            visible = visible && stores.includes(storeVal);
          }}

          if (offer) {{
            visible = visible && discount > 0;
          }}

          card.style.display = visible ? '' : 'none';
        }});
      }}

      function sortCards(criteria) {{
        const cards = Array.from(grid.children);

        cards.sort((a, b) => {{
          if (criteria === 'title-asc' || criteria === 'title-desc') {{
            const ta = a.getAttribute('data-title') || '';
            const tb = b.getAttribute('data-title') || '';
            const cmp = ta.localeCompare(tb, 'es', {{ sensitivity: 'base' }});
            return criteria === 'title-asc' ? cmp : -cmp;
          }}

          if (criteria === 'price-asc' || criteria === 'price-desc') {{
            const pa = getNumberAttr(a, 'data-best-price');
            const pb = getNumberAttr(b, 'data-best-price');

            if (pa === null && pb === null) return 0;
            if (pa === null) return 1;
            if (pb === null) return -1;

            return criteria === 'price-asc' ? pa - pb : pb - pa;
          }}

          if (criteria === 'discount-asc' || criteria === 'discount-desc') {{
            const da = getNumberAttr(a, 'data-discount');
            const db = getNumberAttr(b, 'data-discount');

            if (da === null && db === null) return 0;
            if (da === null) return 1;
            if (db === null) return -1;

            return criteria === 'discount-asc' ? da - db : db - da;
          }}

          if (criteria === 'rating-asc' || criteria === 'rating-desc') {{
            const ra = getNumberAttr(a, 'data-rating');
            const rb = getNumberAttr(b, 'data-rating');

            if (ra === null && rb === null) return 0;
            if (ra === null) return 1;
            if (rb === null) return -1;

            return criteria === 'rating-asc' ? ra - rb : rb - ra;
          }}

          return 0;
        }});

        grid.innerHTML = '';
        cards.forEach(card => grid.appendChild(card));
      }}

      function updateView() {{
        sortCards(select.value);
        applyFilters();
      }}

      function openDetail(card) {{
        const title = card.getAttribute('data-title') || '';
        const author = card.getAttribute('data-author') || '';
        const desc = card.getAttribute('data-description') || '';
        const image = card.getAttribute('data-image') || '';
        const best = getNumberAttr(card, 'data-best-price');
        const msrp = getNumberAttr(card, 'data-msrp');
        const discount = getNumberAttr(card, 'data-discount') || 0;
        const rating = getNumberAttr(card, 'data-rating');
        const formatsStr = card.getAttribute('data-formats') || '';

        modalTitle.textContent = title;
        modalAuthor.textContent = author;
        modalDesc.textContent = desc;
        modalImg.src = image;
        modalImg.onerror = function() {{
          this.onerror = null;
          this.src = 'assets/default_cover.jpg';
        }};

        if (rating != null) {{
          modalRating.textContent = '⭐ ' + rating.toFixed(2) + ' / 5';
        }} else {{
          modalRating.textContent = '';
        }}

        let summary = '';
        if (best != null) {{
          summary += 'Mejor precio: ₡' + best.toFixed(2) + ' ';
        }}
        if (msrp != null) {{
          summary += '(Precio sugerido: ₡' + msrp.toFixed(2) + ') ';
        }}
        if (discount) {{
          summary += ' — Descuento aproximado: ' + discount.toFixed(2) + '%';
        }}
        modalPriceSummary.textContent = summary || 'Sin datos de precio disponibles.';

        const ul = card.querySelector('details ul');
        modalPricesList.innerHTML = ul ? ul.innerHTML : '';

        modalFormats.innerHTML = '';
        const formats = formatsStr.split(',').filter(Boolean);
        if (formats.length === 0) {{
          modalFormats.innerHTML = '<span class="chip">No especificado</span>';
        }} else {{
          formats.forEach(f => {{
            const span = document.createElement('span');
            span.className = 'chip';
            span.textContent = f;
            modalFormats.appendChild(span);
          }});
        }}

        modal.classList.remove('hidden');
      }}

      function setupDetailButtons() {{
        const buttons = document.querySelectorAll('.detail-btn');
        buttons.forEach(btn => {{
          btn.addEventListener('click', () => {{
            const card = btn.closest('.card');
            if (card) openDetail(card);
          }});
        }});
      }}

      function closeModal() {{
        modal.classList.add('hidden');
      }}

      select.addEventListener('change', updateView);
      formatFilter.addEventListener('change', updateView);
      storeFilter.addEventListener('change', updateView);
      offerOnly.addEventListener('change', updateView);

      modalClose.addEventListener('click', closeModal);
      modalBackdrop.addEventListener('click', closeModal);
      window.addEventListener('keydown', (e) => {{
        if (e.key === 'Escape') closeModal();
      }});

      updateView();
      setupDetailButtons();
    }})();
  </script>
</body>
</html>
"""

    OUTPUT_PATH.write_text(html, encoding="utf-8")
    print(f"✅ HTML generado en: {OUTPUT_PATH}")


if __name__ == "__main__":
    generate_html()
