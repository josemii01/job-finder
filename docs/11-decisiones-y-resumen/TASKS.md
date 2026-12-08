## Tasks

### Fase 1: Documentación de fase

- [x] **TASK-01:** Crear `SPEC.md`, `PLAN.md` y `TASKS.md` en `docs/11-decisiones-y-resumen/`.
  - **Agente:** `concept-developer`
  - **Ronda:** 0
- [x] **TASK-02:** Añadir fase 11 en `docs/README.md` y párrafo en `README.md` raíz.
  - **Agente:** `concept-developer`
  - **Ronda:** 0

### Fase 2: Estado y decisión

- [x] **TASK-03:** `OfferStatus.DEFERRED = "pendiente"`; `is_new()` incluye `pendiente`; tests de store y fakes.
  - **Agente:** `code-developer`
  - **Ronda:** 1
- [x] **TASK-04:** `bootstrap/mark_offer.py`, reexport en `bootstrap/__init__.py`; validación de decisión e id; tests.
  - **Agente:** `code-developer`
  - **Ronda:** 1

### Fase 3: Vista y resumen

- [x] **TASK-05:** `ShortlistItemView.id` y `.url` (URL canónica LinkedIn en bootstrap); tests de vista / listado.
  - **Agente:** `code-developer`
  - **Ronda:** 2
- [x] **TASK-06:** Contadores (recolectadas, ya vistas, excluidas, bajo umbral, shortlist) en caso de uso y recolector; `runs.jsonl`; `DailyShortlistView` con resumen también si hay ítems.
  - **Agente:** `code-developer`
  - **Ronda:** 2

### Fase 4: Notebook y cierre

- [x] **TASK-07:** Notebook paso 5 (`bootstrap.mark_offer`); actualizar `test_notebook_daily_shortlist.py` (más de 4 celdas de código).
  - **Agente:** `code-developer`
  - **Ronda:** 3
- [x] **TASK-08:** `CONFIGURACION.md` (decisiones y resumen); `uv run pytest` y ruff; `ROUNDS.md`; SPEC Implementada.
  - **Agente:** `concept-developer`
  - **Ronda:** 3
- [x] **TASK-09:** Tests de ronda 1–2 en verde (`code-tester`).
  - **Agente:** `code-tester`
  - **Ronda:** 3