## Plan

### Análisis de impacto

- **Archivos nuevos:** helper de navegación en `infrastructure/browser/` (o método en `chrome_session` / módulo `open_offer` de bootstrap que delega), `infrastructure/storage/shortlist_export.py` (si no se escribe solo con pathlib en bootstrap), `docs/12-abrir-y-exportar/*`, tests
- **Archivos modificados:** `bootstrap/__init__.py`, `pyproject.toml` (`ignore_imports` Playwright si bootstrap llama a `chrome_session`), notebook, `test_notebook_daily_shortlist.py`, `docs/DATOS.md`, `CONFIGURACION.md`, `README.md`

### Diseño técnico

1. Validar URL en bootstrap o dominio ligero (parsear con `urllib.parse`): `https`, host LinkedIn, path `/jobs/view/`.
2. `open_offer`: `ensure_chrome_open` → `ChromeSession.connect` → `page.goto` (timeouts alineados con listado, `domcontentloaded`) → desconectar Playwright **sin** matar Chrome (mismo `close()` de la fase 10).
3. Export: nombre `data/shortlist-{YYYY-MM-DD}.md`, fecha UTC. Plantilla Markdown mínima (lista o tabla). `export_daily_shortlist(view, *, project_root=None) -> Path`.
4. Notebook paso 6: `bootstrap.export_daily_shortlist(shortlist_view)` y ejemplo `bootstrap.open_offer(shortlist_view.items[0].url)` si hay ítems.

### Estrategia de testing

- **open_offer:** URL inválida no llama a goto; URL válida llama a `FakePage.goto` con esa URL
- **export:** `tmp_path`, contenido con título/empresa/total/url; vacío; sobrescritura
- **notebook:** celdas con ambos símbolos; sin imports prohibidos
- **Comando:** `uv run pytest` · `uv run ruff check` · `uv run lint-imports`

### Riesgos y mitigaciones

- **Riesgo:** `open_offer` importa Playwright en bootstrap → **Mitigación:** solo `chrome_session` / helper browser; `forbidden` + `ignore_imports` como `first_login`.
- **Riesgo:** fase 12 sin `id`/`url` → **Mitigación:** no implementar hasta SPEC 11 Implementada.

### Capas

Infra browser y (opcional) storage; bootstrap fachada; presentación notebook. Dominio: como mucho validación de URL pura si se extrae a un módulo sin I/O.

### Traducción a tests

- **Escenario 1:** Abrir → `test_open_offer.py` (nuevo) con dobles
- **Escenario 2:** Exportar → `test_shortlist_export.py` (nuevo)
- **Escenario 3:** Notebook → `test_notebook_daily_shortlist.py`

### Comprobación de concepto

- **Documento:** `CONFIGURACION.md` y `DATOS.md` (fichero Markdown local, no sale de la máquina)
- **Código:** `bootstrap.open_offer`, `bootstrap.export_daily_shortlist`
- **Manual:** tras listado, exportar y abrir un enlace (no CI)

### Estilo

Ruff; notebook sin salidas; mensajes en español.

### Ronda 1

`open_offer` + validación URL + contrato Playwright + tests.

### Ronda 2

Export Markdown + tests; notebook paso 6.

### Ronda 3

DATOS, CONFIGURACION, README, lint-imports, cierre.
