# Rondas — fase 11 Decisiones y resumen

## Ronda 1

- `OfferStatus.DEFERRED` (`pendiente`); `is_new` en sqlite y fakes.
- `bootstrap.mark_offer`; tests `test_mark_offer`, store, build (pendiente re-puntúa).

## Ronda 2

- `ShortlistItemView.id` / `.url`; `DailyShortlistView.summary`.
- Contadores en `build_daily_shortlist` y `LinkedInJobSearch.skipped_already_seen`; `runs.jsonl` ampliado.

## Ronda 3

- Notebook paso 5; `test_notebook_daily_shortlist` (5 celdas de código).
- `CONFIGURACION.md`, README; `uv run pytest` (103 tests), ruff, lint-imports.

## Cierre

- **Veredicto:** pasa.
- **Manual:** opcional; marcar `pendiente` en sqlite tras listado real.
- **Docs:** SPEC Implementada 2026-12-08.