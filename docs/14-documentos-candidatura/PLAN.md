## Plan

### Análisis de impacto

- **Archivos nuevos:** `docs/14-documentos-candidatura/*`, `cover-letter.example.md`, `cv.example.md`, `src/job_finder/application/generate_cover_letter.py`, `src/job_finder/application/generate_personalized_cv.py`, puertos (`local_llm_client.py`, `offer_snapshot_store.py`, `template_source.py` o equivalente), `src/job_finder/infrastructure/ai/local_chat.py`, `src/job_finder/infrastructure/storage/offer_snapshot.py`, `src/job_finder/infrastructure/storage/application_documents.py`, `src/job_finder/bootstrap/generate_cover_letter.py`, `src/job_finder/bootstrap/generate_personalized_cv.py`, `src/job_finder/bootstrap/local_llm_settings.py`, tests (`test_offer_snapshot.py`, `test_generate_documents.py`, `test_local_chat.py`), plantillas de ejemplo
- **Archivos modificados:** `bootstrap/__init__.py`, `bootstrap/list_daily_shortlist.py`, `notebooks/daily_shortlist.ipynb`, `tests/test_notebook_daily_shortlist.py`, `.gitignore`, `.env.example`, `CONFIGURACION.md`, `docs/DATOS.md`, `docs/README.md`, `README.md`, `pyproject.toml` (solo si hace falta `ignore_imports`)

### Entorno llama.cpp (Qwen3.5-9B)

1. **Arranque manual** (no código del producto): cargar el GGUF del titular, por ejemplo:  
   `...\Qwen3.5-9B-Q4_K_M.gguf`  
   Ruta completa de referencia en esta máquina:  
   `C:\Users\Jose Miguel\Documents\IA\Modelos\HuggingFace\hub\models--axteam--Qwen3.5-9B-GGUF\snapshots\557d48d08797c03394db2877c14a76d094def3ed\Qwen3.5-9B-Q4_K_M.gguf`
2. Exponer API compatible OpenAI (puerto típico documentado en `CONFIGURACION.md`, p. ej. `8080`).
3. En `.env`: `LOCAL_LLM_BASE_URL=http://127.0.0.1:8080/v1`, `LOCAL_LLM_MODEL` = alias que acepte el servidor (documentar el valor probado con Qwen3.5-9B).

### Diseño técnico

1. **Snapshots:** al final de `_run_shortlist` / antes de `_to_view`, escribir JSON por cada `ScoredOffer` en `shortlist.items` (dominio ya tiene `description`). Adaptador `FileOfferSnapshotStore` en `infrastructure/storage/`.
2. **Plantillas:** lectura de `cover-letter.md` y `cv.md` desde `PROJECT_ROOT`; errores `missing local file` simétricos a `check_local_files`.
3. **Casos de uso:** dos factories casi iguales que reciben `TemplateSource`, `ProfileSource`, `OfferSnapshotStore`, `LocalLlmClient`, `ApplicationDocumentWriter`. Mismo esquema de prompt con `document_kind` (`cover_letter` | `cv`).
4. **LLM:** `LocalChatClient` usando `openai.OpenAI(base_url=..., api_key="local")` → `chat.completions.create`. Temperature baja (p. ej. 0.2). Timeout configurable.
5. **Prompt (resumen):** system = reglas de honestidad y formato Markdown; user = plantilla + perfil + metadata de oferta + descripción (truncada si hace falta).
6. **Bootstrap:** leer settings desde env; si faltan, error al generar (listado sigue funcionando sin LLM).
7. **Notebook paso 7:** comentario + celda con `offer_id = shortlist_view.items[0].id` condicional y llamadas a bootstrap.

### Estrategia de testing

- Snapshot write/read y contenido mínimo tras shortlist fake.
- Generación con `FakeLocalLlmClient` que devuelve Markdown prefijado; comprobar rutas bajo `tmp_path/data/applications/`.
- Sin snapshot → no se invoca LLM.
- Notebook: regex en JSON del ipynb para paso 7.
- **Comando:** `uv run pytest` · `uv run ruff check` · `uv run lint-imports`

### Riesgos y mitigaciones

- **Riesgo:** descripción con datos de terceros → **Mitigación:** actualizar `DATOS.md`; solo local; titular revisa salida.
- **Riesgo:** alucinaciones del modelo → **Mitigación:** prompt + revisión humana obligatoria en documentación; no auto-envío.
- **Riesgo:** bootstrap importa `openai`/`ai` → **Mitigación:** imports lazy en funciones de generación; contratos import-linter.
- **Riesgo:** pasada sin shortlist → **Mitigación:** no crear snapshots; paso 7 documenta que antes hay que listar.

### Capas

- **Dominio:** `OfferSnapshot` (modelo frozen) si aporta claridad.
- **Aplicación:** orquestación y prompts (sin HTTP).
- **Infra:** HTTP al LLM, JSON snapshots, escritura Markdown.
- **Bootstrap:** fachada y cableado.
- **Presentación:** notebook paso 7.

### Traducción a tests

- Escenario 1 snapshot → `test_offer_snapshot.py`
- Escenarios 2–3 carta/CV → `test_generate_documents.py`
- Escenario 4 notebook → `test_notebook_daily_shortlist.py`

### Comprobación de concepto

- **Documento:** `CONFIGURACION.md` con comando de arranque llama.cpp y variables `.env`
- **Código:** `bootstrap.generate_cover_letter` / `generate_personalized_cv`
- **Manual:** listar → generar para un id → leer Markdown en `data/applications/`

### Rondas previstas

**Ronda 1:** Docs fase 14, índices, plantillas ejemplo, `.gitignore` / `.env.example`.

**Ronda 2:** Snapshots en listado + storage.

**Ronda 3:** LLM local + casos de uso + bootstrap.

**Ronda 4:** Notebook, tests, DATOS, CONFIGURACION, ROUNDS.md, SPEC → Implementada.