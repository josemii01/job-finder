# job-finder

Ayuda personal de búsqueda de empleo. Recoge ofertas de **LinkedIn** (AI job search), las puntúa con reglas fijas y deja una shortlist de hasta cinco al día. Paquete Python: `job_finder` (Python 3.13, gestionado con [uv](https://docs.astral.sh/uv/)).

Constitución (objetivo, alcance, principios): [docs/CONSTITUTION.md](docs/CONSTITUTION.md). Mapa de capas: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Qué se guarda y qué sale de la máquina: [docs/DATOS.md](docs/DATOS.md). DPIA orientativa (RGPD 35): [docs/dpia.md](docs/dpia.md). AI Act orientativo: [docs/ai-act.md](docs/ai-act.md). Ficha del sistema: [docs/system-card.md](docs/system-card.md). Threat model: [docs/security.md](docs/security.md). Contribución y ramas: [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md). Licencia: [LICENSE](LICENSE) (Apache 2.0) y [NOTICE](NOTICE). Modelos de dominio con Pydantic (inmutables).

Spec, plan y tasks van **por fase** en `docs/` (índice en `docs/README.md`). El ciclo (`docs/CICLO.md`) parte de esos tres ficheros: no los crea, no abre issues ni pull requests, y no usa git salvo que lo pidas.

## Entorno

```text
uv sync
```

Copia `profile.example.md` a `profile.md` y `criteria.example.yaml` a `criteria.yaml`. Esos ficheros, `.env` y `data/` no se versionan. `.env.example` es la plantilla de variables.

### Perfil vs criterios (fase 05b)

- **`profile.md`** es narrativo: resumen, stack con **Dominado** y **En aprendizaje**, qué buscas. El dominio extrae esos términos para la puntuación de stack.
- **`criteria.yaml`** es operativo: `searches`, `limits` (incluye `fit_threshold` de la shortlist), `preferences`, `exclusions`, `rubric`, `rules` y `accepted_languages` en la raíz.

Perfil de Chrome: `data/chrome-profile/` (no rutas `.job-helper/` de Ventura).

#### Migración desde el YAML corto (fase 03)

Si tu `criteria.yaml` local solo tenía `preferences` y `weights`, sustitúyelo copiando la plantilla actual de `criteria.example.yaml` y adaptándola. El cargador **ya no** acepta ese formato: sin `searches` verás un error que nombra el campo. Los pesos pasan a la sección `rubric` (nombres distintos, suma 100). El umbral de shortlist es `limits.fit_threshold`, no `shortlist_threshold`.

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

Desde Python, `ChromeSession.connect()` lee ese puerto y se enlaza por CDP. `close()` solo suelta Playwright; **no** mata Chrome ni borra `data/chrome-port` (así el listado puede reconectar). La política de sesión rechaza automatización (`navigator.webdriver`) y, sin cookie `li_at`, pide iniciar sesión a mano en esa ventana (sin teclear credenciales desde el código).

Si Chrome no arranca, no quedará `data/chrome-port`. Puedes fijar la ruta del ejecutable con la variable de entorno `CHROME_EXECUTABLE`.

## Recolección LinkedIn (fase 06)

Requisitos: Chrome dedicado con CDP (el notebook lo abre con `ensure_chrome_open` / `list_daily_shortlist`, o manualmente con `open_chrome`), sesión con `li_at`, `criteria.yaml` con `searches` y ubicaciones del **mapa geoId** (Unión Europea, España, Polonia — no Madrid/Barcelona en la UI actual). Sin `f_WT`; remoto/híbrido va en el texto de la caja **AI job search** (`Describe the job you want`). Resultados en `/jobs/search-results/` con `keywords` y `geoId` en la URL.

- Límites: `limits.max_searches` / `limits.max_offers_opened` del YAML, con techo 3 búsquedas y 30 fichas abiertas.
- Clics permitidos: enviar búsqueda (Enter) y abrir fichas de oferta. Sin perfiles, Easy Apply ni login automático.
- Si hay captcha, sesión cerrada o actividad inusual: se crea `data/run-block` y **Chrome queda abierto** en esa página; borra `run-block` a mano cuando puedas continuar.
- Si **todas** las búsquedas devuelven 0 tarjetas, la pasada falla (posible cambio de UI), no una shortlist vacía “normal”.

Shortlist con recolector real (tras Chrome y criterios listos):

```text
uv run python -c "from job_finder.bootstrap.linkedin_shortlist import create_linkedin_shortlist_runner; s=create_linkedin_shortlist_runner()(); print(len(s.items), 'ofertas en shortlist')"
```

La variante de fase 04 con `create_daily_shortlist_runner` sigue usando ofertas de ejemplo en memoria.

## Notebook diario (fase 07)

Flujo recomendado en Jupyter (`notebooks/daily_shortlist.ipynb`):

```text
uv sync --group dev
uv run jupyter lab
```

Las celdas usan `from job_finder import bootstrap` (fachada, fase 07b): `bootstrap.check_local_files()`, `bootstrap.first_login()`, `bootstrap.list_daily_shortlist()`.

Orden de celdas:

1. Comprobar `profile.md` y `criteria.yaml`.
2. **Primer login:** `bootstrap.first_login()` — Chrome en `data/chrome-profile/`, sesión a mano, cerrar ventana al terminar.
3. `bootstrap.list_daily_shortlist()` (abre Chrome dedicado si hace falta; no cerrar la ventana hasta que termine).
4. Celda de resultado (resumen de pasada, subnotas, total; vacío → mensaje).
5. Celda opcional: rellenar el dict `decisions` y marcar con `bootstrap.mark_offer` (`rechazado`, `aplicado`, `pendiente`); vacío = no cambia sqlite.
6. Celda opcional: `export_daily_shortlist` y `open_offer` en Chrome dedicado.

Errores de negocio muestran un mensaje claro; errores técnicos un texto genérico sin trazas ni secretos. El notebook versionado no incluye salidas de ejecución.

## Memoria semántica (fase 08, opcional)

Sin `OPENAI_API_KEY` la shortlist del notebook **no cambia**: no hace falta Qdrant ni Mem0 para el flujo diario.

Si quieres memoria local (vectores de `profile.md` y de cada oferta **evaluada** en la pasada, con título y descripción embebidos):

1. En terminal, levanta Qdrant (fuera del notebook):

```text
docker compose -f deploy/qdrant/docker-compose.yml up -d
```

Los datos viven en `data/qdrant-storage/` (ya ignorado por git vía `data/`).

2. Copia `.env.example` a `.env` y define `OPENAI_API_KEY`. Opcional: `QDRANT_URL`, `QDRANT_COLLECTION`.

3. Tras `bootstrap.list_daily_shortlist()`, si la clave y Qdrant responden, se guardan el perfil y las ofertas evaluadas (**no** el YAML de criterios, ni contactos de contratación; empresa y total van solo en metadatos).

4. Conservación: cada oferta lleva `saved_at`. Pasados **30 días**, bórralas a mano:

```text
uv run python -c "from job_finder import bootstrap; print(bootstrap.purge_old_offers(), 'ofertas borradas')"
```

El perfil no se toca en el purge. Errores de API no muestran la clave en el mensaje.

## Datos personales (fase 09, opcional)

Registro de tratamiento en [docs/DATOS.md](docs/DATOS.md): responsable, ficheros locales, qué se envía a OpenAI solo si activas la fase 08, plazos y limitaciones (sin certificación legal ni DPIA formal en el repo).

## Listado real (fase 10)

Correcciones para usar LinkedIn en vivo desde el notebook: `ensure_chrome_open` dentro de `list_daily_shortlist`, selectores en español, extracción de tarjetas y puntuación con título/ubicación, mensajes cuando la shortlist queda vacía. Detalle: [docs/10-correcciones-listado-real/SPEC.md](docs/10-correcciones-listado-real/SPEC.md). Guía local: [CONFIGURACION.md](CONFIGURACION.md).

## Decisiones y resumen (fase 11)

Tras el listado: `DailyShortlistView.summary` (abiertas, ya vistas, excluidas, bajo umbral, shortlist) y `bootstrap.mark_offer(id, "rechazado"|"aplicado"|"pendiente")`. Spec: [docs/11-decisiones-y-resumen/SPEC.md](docs/11-decisiones-y-resumen/SPEC.md).

## Abrir y exportar (fase 12)

Depende de la 11 (`id` y `url` en la vista). `bootstrap.open_offer(url)` abre la ficha en Chrome dedicado (no candidata). `bootstrap.export_daily_shortlist(view)` escribe `data/shortlist-YYYY-MM-DD.md`. Spec: [docs/12-abrir-y-exportar/SPEC.md](docs/12-abrir-y-exportar/SPEC.md).

## Decisiones manuales y export rico (fase 13)

El paso 5 lista ids y solo marca ofertas que pongas en `decisions`. El Markdown exportado incluye ubicación, subnotas, señales e id además de título, empresa, total y URL. Spec: [docs/13-decisiones-manuales-y-export-rico/SPEC.md](docs/13-decisiones-manuales-y-export-rico/SPEC.md).

## Documentos de candidatura (fase 14)

Tras listar: snapshots en `data/offer-snapshots/` y generación local de `cover-letter.md` y `cv.md` por oferta a partir de plantillas en la raíz, con **Qwen3.5-9B** en **llama.cpp** (API HTTP local; el `.gguf` no lo abre el paquete). Fachada: `bootstrap.generate_cover_letter(offer_id)` y `bootstrap.generate_personalized_cv(offer_id)`. Spec: [docs/14-documentos-candidatura/SPEC.md](docs/14-documentos-candidatura/SPEC.md).

## Verificación

```text
uv run pytest
uv run ruff check
uv run ruff format --check
uv run lint-imports
```

Git (solo si lo pides): cada fase va a rama `phase/NN-nombre`, se fusiona en `staging` y se sube `staging`; `main` solo si pides fusionar `staging` → `main`. Detalle: `docs/CICLO.md`.

Las skills están en `.agents/skills/`. Los subagentes, en `.cursor/agents/` y `.opencode/agents/`. En OpenCode usa `/delivery-workflow`. Pensar: `/help-me-to-think`. No instales el paquete APM completo: pisaría este ciclo.
