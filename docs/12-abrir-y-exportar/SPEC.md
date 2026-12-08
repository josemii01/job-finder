## Spec

> Estado: **Implementada** · Creada: 2026-12-08 · Aprobada: 2026-12-08 · Fase: 12 Abrir oferta y exportar Markdown

Va **después** de la fase 11. Usa `ShortlistItemView.id` y `.url`. Añade abrir la ficha en el **Chrome dedicado** (solo navegación; no candidata) y exportar la shortlist del día a Markdown local, sin IA.

### Metadata

- **Componente(s) Afectado(s):** `infrastructure/browser/` (navegación en sesión existente), `bootstrap/` (`open_offer`, export), `bootstrap/__init__.py`, `notebooks/daily_shortlist.ipynb`, `docs/DATOS.md`, `CONFIGURACION.md`
- **Impacto:** Bajo–medio (I/O Chrome y fichero; no cambia rúbrica ni estado sqlite)

### Requerimientos funcionales

- [x] **RF-01:** `bootstrap.open_offer(url)` conecta al Chrome dedicado (`ensure_chrome_open` + `ChromeSession`), navega a `url` y **no** cierra Chrome ni Playwright de forma que mate el proceso de Chrome. El usuario sigue en control de la página.
- [x] **RF-02:** Solo URLs de oferta LinkedIn: host `www.linkedin.com` (o `linkedin.com`) y ruta que empiece por `/jobs/view/`. Cualquier otra URL → error de validación, sin `goto`.
- [x] **RF-03:** Playwright solo en `infrastructure/browser/`. Bootstrap no importa `playwright`; igual que `first_login` / `chrome_session` (ampliar `ignore_imports` en `pyproject.toml` si hace falta).
- [x] **RF-04:** `bootstrap.export_daily_shortlist(view)` (nombre exacto en código) escribe `data/shortlist-YYYY-MM-DD.md` bajo la raíz del proyecto. Fecha UTC del día. Campos por ítem: título, empresa, total, URL. Hasta cinco ítems (los de la vista). Sin embeddings ni APIs.
- [x] **RF-05:** Si `view.items` está vacío, el fichero existe con un encabezado de fecha y una línea de que no hay shortlist (opcionalmente el resumen de la fase 11 si viene en la vista). Devuelve la ruta del fichero.
- [x] **RF-06:** Escritura de Markdown: I/O de texto, no PyYAML. Adaptador en `infrastructure/storage/` (p. ej. `shortlist_export.py`) **o** función en bootstrap que solo usa `pathlib`; el dominio no escribe ficheros.
- [x] **RF-07:** Notebook: **paso 6** llama `bootstrap.open_offer(...)` y `bootstrap.export_daily_shortlist(shortlist_view)` (una o dos celdas). Solo fachada bootstrap. Sin salidas en git.
- [x] **RF-08:** Errores (Chrome ausente, URL inválida, fallo al escribir) → `DailyShortlistError` con `message` seguro; sin trazas ni secretos.

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** Tests con `FakePage` / `tmp_path`; sin LinkedIn real en CI.
- [x] **RNF-02:** `data/shortlist-*.md` no se versiona (`data/` ya en `.gitignore`).
- [x] **RNF-03:** No candidaturas automáticas, no teclear en formularios de LinkedIn.

### Criterios de aceptación

- **Escenario 1:** Abrir
  - **Dado que:** Chrome dedicado está (o puede) abierto y `url` es `/jobs/view/{id}`
  - **Cuando:** `bootstrap.open_offer(url)`
  - **Entonces:** se invoca navegación a esa URL; Chrome sigue abierto; URL ajena a LinkedIn jobs no navega

- **Escenario 2:** Exportar
  - **Dado que:** una `DailyShortlistView` con ítems
  - **Cuando:** `bootstrap.export_daily_shortlist(view)`
  - **Entonces:** existe `data/shortlist-YYYY-MM-DD.md` con título, empresa, total y URL de cada ítem; la función devuelve esa ruta

- **Escenario 3:** Notebook
  - **Cuando:** se leen las celdas
  - **Entonces:** hay paso 6 con `open_offer` y `export_daily_shortlist`; sin `playwright` ni `infrastructure` en el notebook

### Casos de borde y errores

- [x] **CB-01:** Sin `chrome-port` y sin Chrome recuperable → mismo tipo de mensaje que el listado (no error técnico genérico si ya hay mensaje de Chrome).
- [x] **CB-02:** `javascript:` u otros esquemas → rechazo.
- [x] **CB-03:** Exportar dos veces el mismo día: **sobrescribe** el Markdown de esa fecha.

### Huecos

Ninguno. Depende de la fase 11 (`id`/`url` en la vista). No implementar la 12 sin cerrar la 11.

### Documentos que mandan

- `docs/11-decisiones-y-resumen/SPEC.md`
- `docs/05-chrome/SPEC.md`
- `docs/07b-bootstrap-notebook/SPEC.md`
- `docs/09-datos-personales/SPEC.md` / `docs/DATOS.md`
- `docs/CONSTITUTION.md`
