## Plan

### Análisis de impacto

- **Archivos a modificar:**
  - ninguno al empezar (repositorio nuevo)
- **Archivos a crear:**
  - `docs/SPEC.md`, `docs/PLAN.md`, `docs/TASKS.md`, `docs/README.md`
  - `README.md`
  - más adelante, según rondas: `pyproject.toml`, `src/job_finder/`, `tests/`, plantillas `profile.example.md` y `criteria.example.yaml`, `notebooks/daily_shortlist.ipynb`

### Diseño técnico

Capas, de más alta a más baja: `infrastructure`, `application`, `domain`, `shared`. La composición está en `job_finder.bootstrap`.

Casos de uso como fábrica: reciben puertos y devuelven `execute(command)`.

Puertos: `ProfileSource`, `CriteriaSource`, `OfferSource`, `OfferStateStore`, `RunBlocker`, `RunLogWriter`, `SemanticMemory` (solo si entra la ronda de memoria).

Dominio: modelos pydantic inmutables; `exclude_offer`; `fit_score`; `build_search_steps`; extracción de tarjetas y detalle por HTML de fixture; `detect_risk`; presupuesto de volumen; deduplicación.

Infraestructura: YAML y ficheros en `storage/`; Playwright en `browser/`; Mem0 y embeddings en `ai/` si se hace esa ronda.

Presentación: notebook delgado que solo llama a `bootstrap`.

### Estrategia de testing

- **Unitarios:** pytest sobre dominio y shared
- **Lógica de negocio:** pytest sobre application con dobles de los puertos
- **UI:** no aplica (notebook; se comprueba estructura y que llama a bootstrap)
- **Punta a punta:** no contra LinkedIn real; fixtures HTML y `OfferSource` falso
- **Comando:** `uv run pytest`, `uv run ruff check`, `uv run ruff format --check`, `uv run lint-imports`

### Riesgos y mitigaciones

- **Riesgo:** escribir en cajas de LinkedIn puede chocar con sus condiciones → **Mitigación:** acotar clics y escritura; freno de riesgo; la persona acepta el riesgo en la constitución.
- **Riesgo:** el DOM de LinkedIn cambia → **Mitigación:** extraer por enlaces y texto; tests con fixtures, no con clases CSS.
- **Riesgo:** copiar código de job-helper (GPL-3) → **Mitigación:** reescribir; no pegar ese código.
- **Riesgo:** secretos en git → **Mitigación:** ignorar `profile.md`, `criteria.yaml`, `.env`, `data/`.

### Capas

Cada ronda toca la capa que nombra. El dominio no llama a infraestructura. `bootstrap` es el único que crea adaptadores concretos.

### Traducción a tests

- **Escenario 1:** Shortlist con fuente falsa → `tests/application/test_build_daily_shortlist.py`
- **Escenario 2:** Exclusión dura → `tests/domain/test_exclusion.py`
- **Escenario 3:** Estado visto → `tests/application/test_build_daily_shortlist.py`
- **Escenario 4:** Chrome y sesión → `tests/infrastructure/test_chrome_session.py`
- **Escenario 5:** Recolección acotada → `tests/infrastructure/test_linkedin_jobs.py` (dobles de página)
- **Escenario 6:** Freno de riesgo → `tests/domain/test_risk_signal.py` y `tests/application/test_run_brake.py`
- **Escenario 7:** Notebook → `tests/test_notebook_daily_shortlist.py`
- **Escenario 8:** Documentos de trabajo → Comprobación de concepto

### Comprobación de concepto

- **Documento:** `docs/README.md`
  - **Tiene que decir:** spec, plan y tasks están en `docs/` y no se usan issues ni pull requests para el ciclo
  - **Código:** estos ficheros en `docs/`
- **Documento:** `README.md`
  - **Tiene que decir:** qué es el proyecto y que el trabajo vive en `docs/`
  - **Código:** `README.md`

### Estilo

Ruff (E, F, I) y formateo. import-linter con contratos de capas y de independencia de `browser`, `ai` y `storage`.

### Ronda 1

Esqueleto uv, capas vacías, fronteras, plantillas de perfil y criterios, constitución corta en docs si hace falta.

### Ronda 2

Dominio: modelos, exclusiones, rúbrica, shortlist, volumen, deduplicación. Tests con ofertas de juguete.

### Ronda 3

Storage: cargar perfil y criterios, estado sqlite, log y bloqueo. Caso de uso `build_daily_shortlist` con `OfferSource` falso.

### Ronda 4

Chrome: perfil dedicado, CDP, conectar, primer login a mano. Parsers de tarjeta y detalle sobre fixtures HTML.

### Ronda 5

Recolector LinkedIn con límites, freno de riesgo y notebook de cuatro celdas.

### Ronda 6

(Opcional) Mem0, Qdrant, embeddings, purge a mano. Documentar qué se guarda y qué no.
