## Plan

### Análisis de impacto

- **Archivos nuevos:** `src/job_finder/bootstrap/mark_offer.py`, `docs/11-decisiones-y-resumen/*`, tests de mark y de resumen
- **Archivos modificados:** `application/offer_state_store.py`, `infrastructure/storage/offer_state.py`, `infrastructure/browser/linkedin_jobs.py`, `application/build_daily_shortlist.py`, `bootstrap/list_daily_shortlist.py`, `bootstrap/__init__.py`, `notebooks/daily_shortlist.ipynb`, `tests/test_notebook_daily_shortlist.py`, tests de store / build / linkedin_jobs, `CONFIGURACION.md`, `README.md`

### Diseño técnico

1. `OfferStatus.DEFERRED = "pendiente"`. `SqliteOfferStateStore.is_new`: `status is None or status is DEFERRED`. Mismo contrato en fakes de tests.
2. `mark_offer(offer_id, decision, *, project_root=None)`: valida decisión, `store.mark(..., at=now UTC)`, traduce errores a `DailyShortlistError`.
3. `ShortlistItemView`: campos `id: str` y `url: str`. `_to_view` rellena `url` con `https://www.linkedin.com/jobs/view/{id}`.
4. Resumen: el recolector incrementa `skipped_already_seen` al no abrir una tarjeta. `build_daily_shortlist` cuenta `excluded` y `below_threshold` (puntuadas que no entran en `build_shortlist`). Escribir en `runs.jsonl`: `offers_collected`, `skipped_already_seen`, `excluded`, `below_threshold`, `shortlist_count`. Exponer en `DailyShortlistView.summary` (texto de una línea o dataclass congelado). El mensaje de shortlist vacía puede reutilizar esos números.
5. Notebook paso 5: ejemplo `bootstrap.mark_offer(shortlist_view.items[0].id, "pendiente")` (o bucle comentado). El usuario edita ids y decisiones.

Si `OfferSource.collect()` no puede devolver skips, el runner LinkedIn expone un contador leído por bootstrap al componer el log (sin que el dominio importe infra).

### Estrategia de testing

- **Unitarios:** `is_new` con `pendiente`; `mark_offer` con sqlite temporal
- **Caso de uso:** `test_build_daily_shortlist` — no reabre `rechazado`/`aplicado`; reabre `pendiente`; conteos exclusión/umbral
- **Infra:** `test_linkedin_jobs` — no abre tarjetas no nuevas; cuenta skips si se implementa ahí
- **Vista / notebook:** `id` y `url` en vista; test notebook: más de 4 celdas, `bootstrap.mark_offer`, sin imports prohibidos
- **Comando:** `uv run pytest` · `uv run ruff check` · `uv run lint-imports`

### Riesgos y mitigaciones

- **Riesgo:** marcar `pendiente` y que el listado la vuelva a `visto` el mismo día si se relista → **Mitigación:** documentar: relistar el mismo día consume el aplazamiento; es el comportamiento RF-03.
- **Riesgo:** conteo «ya vistas» incompleto si solo mira `collected` → **Mitigación:** contar en el bucle de tarjetas del recolector.

### Capas

Aplicación (puerto estado, caso de uso), storage sqlite, browser (skips), bootstrap (fachada y vista), presentación (notebook).

### Traducción a tests

- **Escenario 1:** Decisión → `test_offer_state_store` + `test_mark_offer` (nuevo)
- **Escenario 2:** Resumen → `test_build_daily_shortlist` y/o test de vista
- **Escenario 3:** Notebook → `test_notebook_daily_shortlist.py`

### Comprobación de concepto

- **Documento:** `CONFIGURACION.md` (paso 5, valores de decisión)
- **Código:** `bootstrap.mark_offer`, `DailyShortlistView.summary`
- **Manual:** tras un listado real, marcar un ítem `pendiente` y comprobar sqlite (no obligatorio en CI)

### Estilo

Ruff; notebook sin salidas; mensajes de usuario en español; API bootstrap sin infra en celdas.

### Ronda 1

Estado `pendiente`, `is_new`, `mark_offer`, export en `__init__.py`.

### Ronda 2

`id`/`url` en la vista; contadores en recolector, caso de uso y `runs.jsonl`; resumen en la vista.

### Ronda 3

Notebook paso 5, test de notebook, CONFIGURACION y cierre.
