## Spec

> Estado: **Implementada** · Creada: 2026-12-06 · Aprobada: 2026-12-06 · Fase: 00 Constitución

### Metadata

- **Componente(s) Afectado(s):** `docs/`
- **Impacto:** Bajo

### Requerimientos funcionales

- [x] **RF-01:** Existe un documento de constitución con objetivo, alcance (qué entra y qué no) y principios.
- [x] **RF-02:** Declara una sola persona en su máquina, sin servicio ni varios usuarios.
- [x] **RF-03:** Declara que no hay login automático, candidaturas ni mensajes.
- [x] **RF-04:** Declara que spec, plan y tasks viven en `docs/` por fase, no en issues ni pull requests.

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** Sin código de producto en esta fase.
- [x] **RNF-02:** Huecos se escriben como huecos, no se inventan.

### Criterios de aceptación

- **Escenario 1:** Constitución presente
  - **Dado que:** el repositorio está abierto
  - **Cuando:** se lee `docs/00-constitucion/`
  - **Entonces:** hay constitución (en esta spec o en un `CONSTITUTION.md`) con objetivo, alcance y principios

- **Escenario 2:** Fuera de alcance
  - **Dado que:** alguien busca login automático o aplicar a ofertas
  - **Cuando:** lee el alcance
  - **Entonces:** eso queda fuera

### Casos de borde y errores

- [x] **CB-01:** Un hueco sin respuesta no se rellena con suposiciones.

### Huecos

Ninguno. Cerrados el 2026-12-06:

- Paquete Python: `job_finder`.
- Única fuente real de ofertas: LinkedIn (el origen falso de la fase 04 no cuenta como portal).

### Documentos que mandan

- `README.md`
- `docs/README.md`
- `docs/CONSTITUTION.md`