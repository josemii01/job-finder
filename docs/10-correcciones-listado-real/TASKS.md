## Tasks

### Fase 1: Documentación de fase

- [x] **TASK-01:** Crear `SPEC.md`, `PLAN.md` y `TASKS.md` en `docs/10-correcciones-listado-real/`.
  - **Agente:** `concept-developer`
  - **Ronda:** 0
- [x] **TASK-02:** Añadir fase 10 en `docs/README.md` y párrafo en `README.md` raíz.
  - **Agente:** `concept-developer`
  - **Ronda:** 3

### Fase 2: Bootstrap y Chrome

- [x] **TASK-03:** `ensure_chrome.py`, export en `bootstrap/__init__.py`, llamada desde `list_daily_shortlist`.
  - **Agente:** `code-developer`
  - **Ronda:** 1
- [x] **TASK-04:** `ChromeSession.close()` sin borrar `chrome-port`; tests `test_chrome_session.py`.
  - **Agente:** `code-developer`
  - **Ronda:** 1
- [x] **TASK-05:** Mensajes de `first_login.py` alineados con listado desde notebook.
  - **Agente:** `code-developer`
  - **Ronda:** 1

### Fase 3: Recolección LinkedIn

- [x] **TASK-06:** `linkedin_jobs.py` — frames, `_goto`, esperas URL y tarjetas.
  - **Agente:** `code-developer`
  - **Ronda:** 2
- [x] **TASK-07:** `search_url.py` — `AI_JOB_SEARCH_INPUT` multidioma.
  - **Agente:** `code-developer`
  - **Ronda:** 2
- [x] **TASK-08:** `job_card.py` — parser DOM actual.
  - **Agente:** `code-developer`
  - **Ronda:** 2
- [x] **TASK-09:** `risk_signal.py` — reCAPTCHA invisible; `test_risk_signal.py`.
  - **Agente:** `code-developer`
  - **Ronda:** 2

### Fase 4: Puntuación y UX del listado

- [x] **TASK-10:** `fit_score.py` y `modality.py` — stack y modalidad con datos reales.
  - **Agente:** `code-developer`
  - **Ronda:** 2
- [x] **TASK-11:** `list_daily_shortlist.py` — mensaje vacío y timeout Playwright.
  - **Agente:** `code-developer`
  - **Ronda:** 2

### Fase 5: Presentación y guía local

- [x] **TASK-12:** `notebooks/daily_shortlist.ipynb` — paso 3 y prints de cierre; sin outputs en git.
  - **Agente:** `code-developer`
  - **Ronda:** 3
- [x] **TASK-13:** `CONFIGURACION.md` — flujo notebook, `offer-state`, `open_lab.py`.
  - **Agente:** `concept-developer`
  - **Ronda:** 3

### Fase 6: Specs de fases anteriores

- [x] **TASK-14:** Ampliación `docs/06-recoleccion/SPEC.md`.
  - **Agente:** `concept-developer`
  - **Ronda:** 3
- [x] **TASK-15:** Ampliación `docs/07-notebook/SPEC.md`.
  - **Agente:** `concept-developer`
  - **Ronda:** 3
- [x] **TASK-16:** Ampliación `docs/05-chrome/SPEC.md`.
  - **Agente:** `concept-developer`
  - **Ronda:** 3

### Fase 7: Verificación y cierre

- [x] **TASK-17:** `uv run pytest` y ruff en código tocado.
  - **Agente:** `code-tester`
  - **Ronda:** 3
- [x] **TASK-18:** Prueba manual documentada en `ROUNDS.md`.
  - **Agente:** `concept-tester`
  - **Ronda:** 3
- [x] **TASK-19:** SPEC en estado Implementada; casillas cerradas.
  - **Agente:** `concept-developer`
  - **Ronda:** 3