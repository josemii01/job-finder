# job-finder

Ayuda personal de búsqueda de empleo. Recoge ofertas de **LinkedIn** (AI job search), las puntúa con reglas fijas y deja una shortlist de hasta cinco al día. Paquete Python: `job_finder` (Python 3.13, gestionado con [uv](https://docs.astral.sh/uv/)).

Constitución (objetivo, alcance, principios): [docs/CONSTITUTION.md](docs/CONSTITUTION.md). Mapa de capas: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Modelos de dominio con Pydantic (inmutables).

Spec, plan y tasks van **por fase** en `docs/` (índice en `docs/README.md`). El ciclo (`docs/CICLO.md`) parte de esos tres ficheros: no los crea, no abre issues ni pull requests, y no usa git salvo que lo pidas.

## Entorno

```text
uv sync
```

Copia `profile.example.md` a `profile.md` y `criteria.example.yaml` a `criteria.yaml`. Esos ficheros, `.env` y `data/` no se versionan. `.env.example` es la plantilla de variables.

El perfil de ejemplo sigue secciones tipo job-helper (Dominado / En aprendizaje, qué busco, etc.), reescritas aquí. El YAML largo está en `criteria.ventura.example.yaml`; el cargador actual usa el formato corto de `criteria.example.yaml` hasta cerrar la **fase 05b** (`docs/05b-perfil-criterios/`). Perfil de Chrome: `data/chrome-profile/` (no `.job-helper/`).

## Shortlist diaria (sin Chrome)

Fase 04: el caso de uso `build_daily_shortlist` usa una fuente falsa en memoria (ofertas de ejemplo), no Playwright ni credenciales.

```text
uv run python -c "from job_finder.bootstrap.daily_shortlist import create_daily_shortlist_runner; s=create_daily_shortlist_runner()(); print(len(s.items), 'ofertas en shortlist')"
```

Crea `data/` si no existe; escribe `data/runs.jsonl` y actualiza `data/offer-state.sqlite`. Si existe `data/run-block`, la ejecución se detiene hasta que borres ese fichero.

## Chrome dedicado (fase 05)

LinkedIn se usa en una ventana de Chrome con perfil propio (`data/chrome-profile/`, fuera de git). El código **no** cierra Chrome ni escribe credenciales: el primer login es **a mano** en esa ventana.

Abrir Chrome con depuración remota en `127.0.0.1` y guardar el puerto en `data/chrome-port`:

```text
uv run python -m job_finder.infrastructure.browser.open_chrome
```

Desde Python, `ChromeSession.connect()` lee ese puerto y se enlaza por CDP. `close()` suelta Playwright y borra `data/chrome-port`; **no** mata el proceso de Chrome. Sin cookie `li_at` verás un error que pide iniciar sesión en esa ventana.

Si Chrome no arranca, no quedará `data/chrome-port`. Puedes fijar la ruta del ejecutable con la variable de entorno `CHROME_EXECUTABLE`.

## Verificación

```text
uv run pytest
uv run ruff check
uv run ruff format --check
uv run lint-imports
```

Git (solo si lo pides): cada fase va a rama `phase/NN-nombre`, se fusiona en `staging` y se sube `staging`; `main` solo si pides fusionar `staging` → `main`. Detalle: `docs/CICLO.md`.

Las skills están en `.agents/skills/`. Los subagentes, en `.cursor/agents/` y `.opencode/agents/`. En OpenCode usa `/delivery-workflow`. Pensar: `/help-me-to-think`. No instales el paquete APM completo: pisaría este ciclo.
