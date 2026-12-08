# Rondas — fase 10 Correcciones y listado real

## Ronda 0

**Task:** TASK-01

**Veredicto:** pasa

- Spec, plan y tasks de la fase 10 creados.

## Ronda 1

**Task:** TASK-03, TASK-04, TASK-05

**Veredicto:** pasa

- `ensure_chrome_open` + integración en `list_daily_shortlist`.
- `chrome-port` persiste tras `ChromeSession.close()`.
- Mensajes de `first_login` alineados con listado desde notebook.

## Ronda 2

**Task:** TASK-06 … TASK-11

**Veredicto:** pasa

- Recolector: frames Playwright, navegación, selectores ES, tarjetas `componentkey`, riesgo reCAPTCHA.
- Puntuación: stack en título/descripción, modalidad desde ubicación.
- Mensajes de shortlist vacía y timeout Playwright.

## Ronda 3

**Task:** TASK-02, TASK-12 … TASK-19

**Veredicto:** pasa

- Notebook, `CONFIGURACION.md`, README e índice `docs/README.md`.
- Ampliaciones en specs 05, 06 y 07.
- `uv run pytest` y ruff en verde.

## Comprobación manual (TASK-18)

**Fecha:** 2026-12-08

**Entorno:** Windows, Chrome dedicado `data/chrome-profile/`, cuenta LinkedIn con `li_at`.

**Pasos:** `uv run jupyter lab` desde raíz → notebook `daily_shortlist.ipynb` → celda 3 `list_daily_shortlist()` tras login previo.

**Resultado:** listado completado; shortlist con ofertas puntuadas (p. ej. 5 entradas con totales 58–70) tras vaciar `offer_state` y criterios de prueba locales. Celda imprime `Listado terminado (N en shortlist).` Alternativa válida: mensaje `sin ofertas hoy (X ofertas revisadas…, ninguna con puntuación ≥ …)`.

## Cierre

**Veredicto:** pasa

- Fase 10 lista para git: rama `phase/10-correcciones-listado-real` desde `staging`, commit y push **solo cuando la persona lo pida** (`docs/CICLO.md`).