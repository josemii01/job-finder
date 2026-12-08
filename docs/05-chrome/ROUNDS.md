# Rondas — fase 05 Chrome y parsers

## Ronda 0

**Task:** TASK-01

**Veredicto:** pasa

- Fase 04 en `staging`: `uv run pytest` 35 passed; ruff ok; `lint-imports` 5 KEPT.
- Rama `phase/05-chrome` desde `staging`.

**Linter:** ruff E,F,I y formato.

**Docs desfasadas:** ninguna.

**Comprobaciones fallidas:** ninguna.

## Ronda 1

**Task:** TASK-02

**Veredicto:** pasa

- `domain/job_card.py`, `domain/offer_detail.py`, fixtures `tests/fixtures/ai_job_*.html`.
- Tests de dominio: escenarios 2–3, RF-05, CB-03.

**Linter:** ruff E,F,I y formato.

**Docs desfasadas:** ninguna.

**Comprobaciones fallidas:** ninguna.

## Ronda 2

**Task:** TASK-03, TASK-04

**Veredicto:** pasa

- `open_chrome.py`, `chrome_session.py`, dependencia `playwright`.
- README sección Chrome dedicado.
- Tests mockeados: `test_open_chrome.py`, `test_chrome_session.py`.

**Linter:** ruff E,F,I y formato.

**Docs desfasadas:** ninguna.

**Comprobaciones fallidas:** ninguna.

## Cierre

**Veredicto:** pasa

- `uv run pytest`: 44 passed. `lint-imports` 5 KEPT (Playwright solo en browser).
- Spec **Implementada**; tasks 05–06 verificadas.

**Observaciones:** sin commit ni PR hasta OK de la persona.