# Rondas — fase 04 Shortlist falsa

## Ronda 0

**Task:** TASK-01

**Veredicto:** pasa

- Fases 02 y 03: `uv run pytest` 28 passed; ruff ok; `lint-imports` 5 KEPT.
- Rama `phase/04-shortlist-falsa` creada desde `staging`.

**Linter:** ruff E,F,I y formato.

**Docs desfasadas:** ninguna.

**Comprobaciones fallidas:** ninguna.

## Ronda 1

**Task:** TASK-02, TASK-03, TASK-04

**Veredicto:** pasa

- Puerto `OfferSource`, `build_daily_shortlist`, `InMemoryOfferSource`, `bootstrap/daily_shortlist.create_daily_shortlist_runner`.
- Tests `tests/application/`: escenarios 1–3, CB-01, CB-02, rechazadas; bootstrap sin Chrome.
- `uv run pytest`: 35 passed. Ruff ok. `lint-imports` 5 KEPT (excepción documentada: bootstrap compone `YamlCriteriaSource`).
- README: sección shortlist sin Chrome.

**Linter:** ruff E,F,I y formato.

**Docs desfasadas:** ninguna.

**Comprobaciones fallidas:** ninguna.