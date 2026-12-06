# Rondas — fase 01 Esqueleto

## Ronda 0

**Task:** TASK-01

**Veredicto:** pasa

- Constitución: paquete `job_finder`, una persona, local, sin login automático.
- Spec de esta fase: huecos ninguno; Python 3.13.

## Ronda 1

**Tasks:** TASK-02, TASK-03, TASK-04

**Veredicto:** pasa

- `uv sync` con Python 3.13.18; `uv.lock` generado.
- Capas `shared`, `domain`, `application`, `infrastructure/{browser,storage,ai}`, `bootstrap`.
- import-linter: 5 contratos KEPT. Un test inyecta `import playwright` en dominio y el contrato «Playwright solo en browser» se rompe.
- `uv run pytest`: 5 passed. `ruff check` y `ruff format --check`: ok.
- Plantillas ficticias; `.gitignore` cubre `profile.md`, `criteria.yaml`, `.env`, `data/`.
- **Docs desfasadas (antes de TASK-03):** README sin comandos. TASK-03 añade `uv sync` y los cuatro checks.

**Linter:** ruff E,F,I y formato.

**Comprobaciones fallidas:** ninguna.

## Cierre

**Task:** TASK-05 (`concept-tester`)

**Veredicto:** pasa

- README: `uv sync` y los cuatro checks. Plantillas y qué no se versiona.
- `profile.example.md` / `criteria.example.yaml`: Ada Ejemplo, datos de juguete; `accepted_languages` y `desired_seniority` presentes.
- `.gitignore`: `profile.md`, `criteria.yaml`, `.env`, `data/`.
- Código: capas vacías, sin shortlist ni Playwright.
- `requires-python = ">=3.13,<3.14"`.

**Ficheros de docs:** `README.md`, esta spec (estado Implementada).

**Observaciones:** ninguna.
