## Spec

> Estado: **Implementada** · Creada: 2026-12-06 · Aprobada: 2026-12-06 · Fase: 01 Esqueleto

### Metadata

- **Componente(s) Afectado(s):** raíz del paquete, `src/job_finder/`, `tests/`
- **Impacto:** Medio

### Requerimientos funcionales

- [x] **RF-01:** El proyecto es un paquete Python gestionado con uv. El módulo se llama `job_finder`.
- [x] **RF-02:** Existen las capas `shared`, `domain`, `application`, `infrastructure` (`browser`, `storage`, `ai`) y `bootstrap`.
- [x] **RF-03:** Hay plantillas `profile.example.md` y `criteria.example.yaml` con datos ficticios. `profile.md`, `criteria.yaml`, `.env` y `data/` no se versionan.
- [x] **RF-04:** `uv run pytest`, `uv run ruff check`, `uv run ruff format --check` y `uv run lint-imports` terminan bien sobre el esqueleto.

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** import-linter: capas de más alta a más baja; `browser`, `ai` y `storage` independientes; Playwright solo en `browser`; YAML solo en `storage`; LangChain/LangGraph/Mem0 solo en `ai`.
- [x] **RNF-02:** Sin lógica de shortlist ni navegador en esta fase.
- [x] **RNF-03:** Las pruebas no usan red.

### Criterios de aceptación

- **Escenario 1:** Sync y checks
  - **Dado que:** hay `pyproject.toml` y lock
  - **Cuando:** se corre `uv sync` y los cuatro comandos de verificación
  - **Entonces:** todos salen 0

- **Escenario 2:** Fronteras
  - **Dado que:** un import ilegal (p. ej. dominio importa Playwright)
  - **Cuando:** corre `lint-imports`
  - **Entonces:** falla el contrato correspondiente

- **Escenario 3:** Secretos fuera
  - **Dado que:** alguien crea `profile.md` o `.env`
  - **Cuando:** se mira gitignore
  - **Entonces:** esos caminos están ignorados

### Casos de borde y errores

- [x] **CB-01:** Python distinto de 3.13: el manifiesto lo rechaza.

### Huecos

Ninguno. Paquete `job_finder` y Python 3.13, según constitución.

### Documentos que mandan

- `docs/00-constitucion/SPEC.md`
- `README.md`
