## Tasks

### Fase 1: Documentación de fase

- [x] **TASK-01:** Crear `SPEC.md`, `PLAN.md` y `TASKS.md` en `docs/14-documentos-candidatura/`.
- [x] **TASK-02:** Añadir fase 14 en `docs/README.md` y `README.md` raíz.

### Fase 2: Plantillas y configuración

- [x] **TASK-03:** Añadir `cover-letter.example.md` y `cv.example.md` en la raíz del proyecto.
- [x] **TASK-04:** Actualizar `.gitignore` (`cover-letter.md`, `cv.md`) y `.env.example` (`LOCAL_LLM_BASE_URL`, `LOCAL_LLM_MODEL`, `LOCAL_LLM_TIMEOUT_S` opcional).
- [x] **TASK-05:** `CONFIGURACION.md`: arranque llama.cpp con GGUF Qwen3.5-9B (ruta de ejemplo en Windows), variables `.env`, comprobación rápida del servidor.

### Fase 3: Snapshots de ofertas

- [x] **TASK-06:** Modelo `OfferSnapshot` (dominio) y puerto `OfferSnapshotStore` en aplicación.
- [x] **TASK-07:** `infrastructure/storage/offer_snapshot.py` → `data/offer-snapshots/{id}.json`.
- [x] **TASK-08:** Integrar escritura de snapshots al final del flujo de `list_daily_shortlist` (solo ítems de la shortlist).
- [x] **TASK-09:** Tests de snapshot (`tmp_path`, shortlist fake).

### Fase 4: Cliente LLM local

- [x] **TASK-10:** `application/local_llm_client.py` (Protocol) y `infrastructure/ai/local_chat.py` (OpenAI SDK + `base_url` local).
- [x] **TASK-11:** `bootstrap/local_llm_settings.py` lee env; sin settings → error claro al generar.
- [x] **TASK-12:** Tests con doble HTTP/LLM (sin red real).

### Fase 5: Carta de presentación

- [x] **TASK-13:** Caso de uso `generate_cover_letter` + escritura en `data/applications/{id}/cover-letter.md`.
- [x] **TASK-14:** `bootstrap.generate_cover_letter(offer_id) -> Path` y export en `bootstrap/__init__.py`.
- [x] **TASK-15:** Tests escenario carta (plantilla + snapshot + fake LLM).

### Fase 6: CV personalizado

- [x] **TASK-16:** Caso de uso `generate_personalized_cv` + `data/applications/{id}/cv.md`.
- [x] **TASK-17:** `bootstrap.generate_personalized_cv(offer_id) -> Path`.
- [x] **TASK-18:** Tests escenario CV (reutilizar harness de TASK-15).

### Fase 7: Notebook y datos personales

- [x] **TASK-19:** Paso 7 en `notebooks/daily_shortlist.ipynb` (documentación + ejemplo por `offer_id`).
- [x] **TASK-20:** Ampliar `tests/test_notebook_daily_shortlist.py` para paso 7.
- [x] **TASK-21:** Actualizar `docs/DATOS.md` (snapshots, applications, flujo hacia LLM local).

### Fase 8: Cierre

- [x] **TASK-22:** `uv run pytest`, `uv run ruff check`, `uv run lint-imports`.
- [x] **TASK-23:** Crear `ROUNDS.md`; marcar SPEC **Implementada** y casillas de este `TASKS.md`.