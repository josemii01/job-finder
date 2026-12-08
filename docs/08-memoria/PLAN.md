## Plan

### Análisis de impacto

- **Archivos a crear:** `infrastructure/ai/semantic_memory.py`, `application/purge_old_offers.py`, bootstrap de purge, `.mem0/docker-compose.yml`, tests con dobles

### Diseño técnico

Puerto `SemanticMemory`. Mem0 inferencia off. `AiSettings` por parámetro, no `.env` dentro del caso de uso. Embeddings OpenAI; el perfil vectorizado es el markdown local, no `criteria.yaml`. No copiar `.mem0/` de job-helper. El notebook no gana imports de `ai/`: purge y settings entran por `job_finder.bootstrap` (fase 07b). Qdrant se arranca en terminal, no en una celda.

### Estrategia de testing

- **Unitarios:** semantic_memory y purge con fakes
- **Lógica de negocio:** purge
- **UI:** No aplica
- **Punta a punta:** No aplica
- **Comando:** pytest `tests/infrastructure/test_semantic_memory.py`

### Riesgos y mitigaciones

- **Riesgo:** clave en trazas → **Mitigación:** `from None` en errores de memoria.

### Capas

`application` (puerto, purge) e `infrastructure/ai`.

### Traducción a tests

- **Escenario 1:** Guardar → `test_semantic_memory.py`
- **Escenario 2:** Purge → `test_purge_old_offers.py`
- **Escenario 3:** Sin esta fase → Comprobación de concepto (fase 07 sigue)

### Comprobación de concepto

- **Documento:** README
  - **Tiene que decir:** Qdrant local, qué se envía, purge a mano, opcional
  - **Código:** `semantic_memory.py`

### Estilo

Ruff. import-linter ai.

### Ronda 1

Adaptador Mem0 y settings.

### Ronda 2

Purge y README.
