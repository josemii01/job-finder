# Rondas — fase 05b Perfil y criterios

## Ronda 0

**Task:** TASK-01

**Veredicto:** pasa

- Fase 05: `uv run pytest` en verde en `staging`.
- Rama `phase/05b-perfil-criterios` creada desde `staging`.

## Ronda 1

**Task:** TASK-02

**Veredicto:** pasa

- `domain/profile_terms.py`, tests con `profile.example.md`.

## Ronda 2

**Task:** TASK-03, TASK-04, TASK-05, TASK-06

**Veredicto:** pasa

- `SearchStep`, `Limits`, loader largo, `criteria.example.yaml` oficial (sin ventura).
- `build_daily_shortlist` usa `limits.fit_threshold` y términos de perfil en `score_offer`.
- `session_policy` + `ChromeSession` (`webdriver`, `li_at`).
- README: perfil vs criterios y migración YAML corto.

## Ronda 3

**Task:** TASK-07, TASK-08

**Veredicto:** pasa

- `uv run pytest`: 54 passed (suite actual).
- `uv run ruff check` y `lint-imports`.
- SPEC y TASKS en estado Implementada.