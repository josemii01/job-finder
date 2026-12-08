## Tasks

### Fase 1: Documentación de fase

- [x] **TASK-01:** Crear `SPEC.md`, `PLAN.md` y `TASKS.md` en `docs/12-abrir-y-exportar/`.
  - **Agente:** `concept-developer`
  - **Ronda:** 0
- [x] **TASK-02:** Añadir fase 12 en `docs/README.md` y párrafo en `README.md` raíz.
  - **Agente:** `concept-developer`
  - **Ronda:** 0

### Fase 2: Abrir oferta

- [ ] **TASK-03:** `bootstrap.open_offer(url)`: validar URL LinkedIn `/jobs/view/`, `ensure_chrome_open`, navegar, no matar Chrome; `ignore_imports` si aplica; tests con dobles.
  - **Agente:** `code-developer`
  - **Ronda:** 1

### Fase 3: Exportar Markdown

- [ ] **TASK-04:** `bootstrap.export_daily_shortlist(view)` escribe `data/shortlist-YYYY-MM-DD.md` (título, empresa, total, URL); tests con `tmp_path`.
  - **Agente:** `code-developer`
  - **Ronda:** 2

### Fase 4: Notebook y cierre

- [ ] **TASK-05:** Notebook paso 6 (`open_offer` y `export_daily_shortlist`); actualizar `test_notebook_daily_shortlist.py`.
  - **Agente:** `code-developer`
  - **Ronda:** 2
- [ ] **TASK-06:** `docs/DATOS.md`, `CONFIGURACION.md`, README; pytest, ruff, lint-imports; `ROUNDS.md`; SPEC Implementada.
  - **Agente:** `concept-developer`
  - **Ronda:** 3
- [ ] **TASK-07:** Tests de las rondas 1–2 en verde.
  - **Agente:** `code-tester`
  - **Ronda:** 3
