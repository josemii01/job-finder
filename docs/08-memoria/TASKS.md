## Tasks

### Fase 1: Preparación

- [ ] **TASK-01:** Decidir si esta fase entra. Si no, marcar el resto como no aplica y cerrar.
  - **Agente:** `concept-developer`
  - **Ronda:** 0

### Fase 2: Implementación

- [ ] **TASK-02:** Puerto e implementación Mem0/Qdrant sin inferencia; embeddings OpenAI `text-embedding-3-small` (no OpenCode de job-helper); texto enviado = `profile.md` + título/descripción; sin `hiring_contact`. Compose de Qdrant propio, no copiar el de Ventura.
  - **Agente:** `code-developer`
  - **Ronda:** 1
- [ ] **TASK-03:** `purge_old_offers` reexportado en `bootstrap.purge_old_offers` y compose local de Qdrant (fuera del notebook).
  - **Agente:** `code-developer`
  - **Ronda:** 2
- [ ] **TASK-04:** README: embeddings, plazos, cómo borrar.
  - **Agente:** `concept-developer`

### Fase 3: Verificación

- [ ] **TASK-05:** Tests con dobles; la clave no aparece en errores.
  - **Agente:** `code-tester`
- [ ] **TASK-06:** Spec y README: mismo alcance de textos enviados.
  - **Agente:** `concept-tester`
