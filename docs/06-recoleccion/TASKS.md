## Tasks

### Fase 1: Preparación

- [ ] **TASK-01:** Fases 05 y 05b en verde.
  - **Agente:** `code-tester`
  - **Ronda:** 0

### Fase 2: Implementación

- [ ] **TASK-02:** `build_search_steps` desde `criteria.searches`; mapa geoId de **esta** spec (no el de job-helper: Madrid no verificado); `/jobs/search-results/`, `keywords`, sin `f_WT`; riesgo, presupuesto (techo de dominio + `limits` YAML) y `RunBrake`.
  - **Agente:** `code-developer`
  - **Ronda:** 1
- [ ] **TASK-03:** `LinkedInJobSearch` como `OfferSource` (caja AI job search, límites, no reabrir, lote a 0 tarjetas falla).
  - **Agente:** `code-developer`
  - **Ronda:** 2
- [ ] **TASK-04:** README: límites, AI job search, `geoId`, `run-block`, Chrome se deja abierto si hay riesgo.
  - **Agente:** `concept-developer`

### Fase 3: Verificación

- [ ] **TASK-05:** Tests con dobles; ningún test pega a LinkedIn.
  - **Agente:** `code-tester`
- [ ] **TASK-06:** Constitución y spec: mismos clics y escrituras.
  - **Agente:** `concept-tester`
