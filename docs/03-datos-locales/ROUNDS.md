# Rondas — fase 03 Datos locales

## Ronda 0

**Task:** TASK-01

**Veredicto:** pasa

- Dominio (fase 02): `uv run pytest` 17 passed; ruff ok; `lint-imports` 5 contratos KEPT.

**Linter:** ruff E,F,I y formato.

**Docs desfasadas:** ninguna.

**Comprobaciones fallidas:** ninguna.

## Ronda 1

**Tasks:** TASK-02

**Veredicto:** pasa

- PyYAML en dependencias. Puertos `CriteriaSource` y `ProfileSource`. Adaptadores `YamlCriteriaSource` y `FileProfileSource`.
- Errores con campo/ruta. CB-01: sin `accepted_languages` no carga.
- Tests en directorio temporal. import-linter: YAML solo en storage KEPT.

**Linter:** ruff E,F,I y formato.

**Docs desfasadas:** ninguna.

**Comprobaciones fallidas:** ninguna.

## Ronda 2

**Tasks:** TASK-03, TASK-04

**Veredicto:** pasa

- Sqlite `offer-state` (visto/rechazado/aplicado, UTC); se crea al primer marcado. `runs.jsonl` sin secretos. `run-block` solo lectura.
- Tests en temp: estado, log, bloqueo; loaders reejecutados. `uv run pytest` 28 passed. import-linter: YAML solo storage KEPT.

**Linter:** ruff E,F,I y formato.

**Docs desfasadas:** ninguna (README ya indica copiar plantillas).

**Comprobaciones fallidas:** ninguna.

## Cierre

**Task:** TASK-05 (`concept-tester`)

**Veredicto:** pasa

- README: copiar `profile.example.md` → `profile.md` y `criteria.example.yaml` → `criteria.yaml`.
- `data/` en `.gitignore`. YAML solo en `infrastructure/storage/criteria.py`. Sin Chrome ni shortlist de producto en esta fase.
- Loaders, sqlite, jsonl y run-block cumplen la spec.

**Ficheros de docs:** `README.md`, esta spec (estado Implementada).

**Observaciones:** ninguna.
