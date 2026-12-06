## Tasks

### Fase 1: Preparación

- [ ] **TASK-01:** Dejar spec, plan y tasks en `docs/` y el README de raíz. Sin issues ni pull requests.
  - **Agente:** `concept-developer`
  - **Ronda:** 0

### Fase 2: Implementación

- [ ] **TASK-02:** Esqueleto del paquete: uv, capas, import-linter, ruff, pytest, plantillas `profile.example.md` y `criteria.example.yaml`, gitignore de perfil real, criterios, `.env` y `data/`.
  - **Agente:** `code-developer`
  - **Ronda:** 1
- [ ] **TASK-03:** Dominio: modelos, exclusiones, rúbrica de seis notas, umbral, top 5, presupuesto de volumen, deduplicación.
  - **Agente:** `code-developer`
  - **Ronda:** 2
- [ ] **TASK-04:** Storage y shortlist con fuente falsa: cargar perfil y criterios, estado visto/rechazado/aplicado, log y bloqueo, `build_daily_shortlist` cableado en bootstrap.
  - **Agente:** `code-developer`
  - **Ronda:** 3
- [ ] **TASK-05:** Chrome dedicado, CDP en localhost, primer login a mano; extraer tarjetas y detalle desde fixtures HTML.
  - **Agente:** `code-developer`
  - **Ronda:** 4
- [ ] **TASK-06:** Recolector LinkedIn (límites, no reabrir, pausas, freno de riesgo) y notebook de cuatro celdas sin salidas en git.
  - **Agente:** `code-developer`
  - **Ronda:** 5
- [ ] **TASK-07:** (Opcional) Memoria semántica local, purge a mano, contactos de contratación fuera de disco y de la API.
  - **Agente:** `code-developer`
  - **Ronda:** 6
- [ ] **TASK-08:** Al cerrar cada bloque, actualizar `docs/` si el código ha divergido. Si no, se marca hecha sin editar.
  - **Agente:** `concept-developer`

### Fase 3: Verificación

- [ ] **TASK-09:** Tests de cada ronda según el plan (`pytest`, ruff, import-linter). Sin red ni LinkedIn real.
  - **Agente:** `code-tester`
- [ ] **TASK-10:** Comprobar que spec, plan y README dicen lo mismo que el código.
  - **Agente:** `concept-tester`

Git y GitHub (push, issues, pull requests) solo si la persona lo pide. No hay tasks de pull request.
