# Rondas — fase 08 Memoria semántica

## Ronda 0

**Task:** TASK-01

**Veredicto:** pasa

- La fase entra (memoria opcional con shortlist intacta sin clave).

## Ronda 1

**Task:** TASK-02

**Veredicto:** pasa

- Puerto `SemanticMemory`, `AiSettings`, adaptador Mem0 + Qdrant + OpenAI (`infer=False`).
- Compose propio `deploy/qdrant/docker-compose.yml`.
- Listado cablea memoria solo si hay `OPENAI_API_KEY` y Qdrant responde.

## Ronda 2

**Task:** TASK-03

**Veredicto:** pasa

- `application.purge_old_offers` y `bootstrap.purge_old_offers`.

## Ronda 3

**Task:** TASK-04, TASK-05, TASK-06

**Veredicto:** pasa

- Tests con dobles (`test_purge_old_offers`, `test_semantic_memory`).
- README y SPEC alineados.

## Cierre

**Veredicto:** pasa

- `uv run pytest`, `ruff check`, `lint-imports` verdes.
- Mem0 solo en `infrastructure/ai/`; notebook sin celda nueva.