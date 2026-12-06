## Spec

> Estado: **Borrador** · Creada: 2026-12-06 · Aprobada: — · Fase: 00 Constitución

### Metadata

- **Componente(s) Afectado(s):** `docs/`
- **Impacto:** Bajo

### Requerimientos funcionales

- [ ] **RF-01:** Existe un documento de constitución con objetivo, alcance (qué entra y qué no) y principios.
- [ ] **RF-02:** Declara una sola persona en su máquina, sin servicio ni varios usuarios.
- [ ] **RF-03:** Declara que no hay login automático, candidaturas ni mensajes.
- [ ] **RF-04:** Declara que spec, plan y tasks viven en `docs/` por fase, no en issues ni pull requests.

### Requerimientos no funcionales (límites)

- [ ] **RNF-01:** Sin código de producto en esta fase.
- [ ] **RNF-02:** Huecos se escriben como huecos, no se inventan.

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

- [ ] **CB-01:** Un hueco sin respuesta no se rellena con suposiciones.

### Huecos

- Nombre público del paquete (por defecto `job_finder`).
- Si LinkedIn es la única fuente.

### Documentos que mandan

- `README.md`
- `docs/README.md`
