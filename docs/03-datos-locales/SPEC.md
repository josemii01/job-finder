## Spec

> Estado: **Borrador** · Creada: 2026-12-06 · Aprobada: — · Fase: 03 Datos locales

### Metadata

- **Componente(s) Afectado(s):** `src/job_finder/infrastructure/storage/`, puertos en `application/`
- **Impacto:** Medio

### Requerimientos funcionales

- [ ] **RF-01:** Se carga `criteria.yaml` a `Criteria`. Falta `preferences.desired_seniority` o rúbrica inválida: error que nombra el campo.
- [ ] **RF-02:** Se carga `profile.md` en UTF-8. Ausente, ilegible o vacío: error con la ruta.
- [ ] **RF-03:** Estado de ofertas en sqlite local: id, visto / rechazado / aplicado, fecha UTC. Sin descripciones.
- [ ] **RF-04:** Log de ejecuciones en `data/runs.jsonl` (una línea JSON por pasada, sin secretos ni cookies).
- [ ] **RF-05:** Bloqueo en `data/run-block`. Mientras exista, ninguna ejecución arranca. Solo se quita a mano.

### Requerimientos no funcionales (límites)

- [ ] **RNF-01:** YAML solo en `storage/`.
- [ ] **RNF-02:** `data/` ignorado por git.
- [ ] **RNF-03:** Sin Chrome ni shortlist completa en esta fase.

### Criterios de aceptación

- **Escenario 1:** Carga válida
  - **Dado que:** existen las copias locales de las plantillas bien rellenas
  - **Cuando:** se cargan perfil y criterios
  - **Entonces:** hay `Criteria` y texto de perfil

- **Escenario 2:** Carga inválida
  - **Dado que:** falta seniority o el fichero de perfil
  - **Cuando:** se carga
  - **Entonces:** error con el campo o la ruta; no hay traza de secretos

- **Escenario 3:** Estado
  - **Dado que:** se marca una oferta como vista
  - **Cuando:** se pregunta por ese id
  - **Entonces:** no se considera nueva

### Casos de borde y errores

- [ ] **CB-01:** `criteria.yaml` sin `accepted_languages`: no carga (o se documenta el default; no se inventa).
- [ ] **CB-02:** sqlite ausente: se crea al primer marcado.

### Huecos

Ninguno.

### Documentos que mandan

- `docs/02-dominio/SPEC.md`
- `profile.example.md`
- `criteria.example.yaml`
