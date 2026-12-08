## Spec

> Estado: **Implementada** · Creada: 2026-12-08 · Aprobada: 2026-12-08 · Fase: 07b Fachada bootstrap (notebook)

Referencia de producto: [venturars/job-helper](https://github.com/venturars/job-helper) (`from job_helper import bootstrap`). **Reescritura:** no copiar `src/job_helper`.

Va **después** de la fase 07 (notebook de cuatro celdas) y **antes** de la 08 (memoria, opcional). Unifica la API pública que ve el notebook.

### Metadata

- **Componente(s) Afectado(s):** `src/job_finder/bootstrap/__init__.py`, `notebooks/daily_shortlist.ipynb`, `docs/README.md`, `docs/ARCHITECTURE.md`
- **Impacto:** Bajo (contrato de presentación; no cambia recolección ni rúbrica)

### Requerimientos funcionales

- [x] **RF-01:** `bootstrap/__init__.py` reexporta al menos `DailyShortlistError`, `check_local_files`, `list_daily_shortlist`, `DailyShortlistView`, `first_login`. `__all__` explícito.
- [x] **RF-02:** El notebook usa `from job_finder import bootstrap` y llama `bootstrap.check_local_files()`, `bootstrap.first_login()`, `bootstrap.list_daily_shortlist()`, `except bootstrap.DailyShortlistError`. No importa dominio, infraestructura ni submódulos.
- [x] **RF-03:** `from job_finder import bootstrap` funciona (subpaquete; no hace falta llenar `job_finder/__init__.py`).
- [x] **RF-04:** Notebook sin salidas. Markdown de cuatro pasos y troubleshooting breve (run-block, login, Chrome abierto) sin Qdrant ni OpenCode.

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** import-linter: no ampliar Playwright fuera de `browser/` salvo excepciones ya documentadas.
- [x] **RNF-02:** No copiar `src/job_helper` ni rutas `.job-helper/`.

### Criterios de aceptación

- **Escenario 1:** Fachada
  - **Dado que:** se importa `job_finder.bootstrap`
  - **Cuando:** se inspecciona el módulo
  - **Entonces:** existen `list_daily_shortlist` y `first_login`

- **Escenario 2:** Notebook
  - **Dado que:** se leen las celdas de código
  - **Cuando:** se buscan imports
  - **Entonces:** hay `from job_finder import bootstrap` y no hay `job_finder.domain` ni `infrastructure`

### Casos de borde y errores

- [x] **CB-01:** Importar `bootstrap` no arranca Chrome ni Playwright.

### Huecos

Ninguno.

### Documentos que mandan

- `docs/07-notebook/SPEC.md`
- `docs/ARCHITECTURE.md`
