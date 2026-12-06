## Spec

> Estado: **Borrador** · Creada: 2026-12-06 · Aprobada: — · Fase: 02 Dominio

### Metadata

- **Componente(s) Afectado(s):** `src/job_finder/domain/`, `tests/domain/`
- **Impacto:** Alto

### Requerimientos funcionales

- [ ] **RF-01:** Modelos inmutables de criterio, oferta, subnotas y shortlist (`frozen=True`, sin campos extra).
- [ ] **RF-02:** `exclude_offer` descarta por título, descripción, tecnologías, idiomas exigidos, seniority, empresas, sectores o tipo de contrato.
- [ ] **RF-03:** Seis subnotas 0–100: stack, seniority, modalidad y ubicación, salario, confianza de empresa, tamaño. Total = suma ponderada. Los pesos suman 100.
- [ ] **RF-04:** Shortlist: ofertas con total ≥ umbral, ordenadas de mayor a menor, como máximo cinco.
- [ ] **RF-05:** Presupuesto de volumen: tope de búsquedas y de ofertas abiertas.
- [ ] **RF-06:** Deduplicación por identificador de oferta.
- [ ] **RF-07:** Si no hay salario publicado, ese criterio no penaliza cuando la regla lo dice.

### Requerimientos no funcionales (límites)

- [ ] **RNF-01:** Dominio sin I/O, sin Playwright, sin YAML, sin modelos de IA.
- [ ] **RNF-02:** Puntuación determinista: misma oferta y mismos criterios → misma nota.
- [ ] **RNF-03:** Sin navegador ni ficheros en esta fase.

### Criterios de aceptación

- **Escenario 1:** Exclusión
  - **Dado que:** el título contiene una palabra excluida
  - **Cuando:** se evalúa la oferta
  - **Entonces:** queda fuera y no se puntúa

- **Escenario 2:** Top 5
  - **Dado que:** hay más de cinco ofertas por encima del umbral
  - **Cuando:** se arma la shortlist
  - **Entonces:** quedan las cinco de mayor total

- **Escenario 3:** Determinismo
  - **Dado que:** la misma oferta y los mismos criterios
  - **Cuando:** se puntúa dos veces
  - **Entonces:** las seis notas y el total coinciden

### Casos de borde y errores

- [ ] **CB-01:** Rúbrica que no suma 100: el modelo de criterios no carga.
- [ ] **CB-02:** Ninguna oferta supera el umbral: shortlist vacía.
- [ ] **CB-03:** Dos ofertas con el mismo id: una sola.

### Huecos

Fórmulas exactas de cada subnota (umbrales de stack, mapa de seniority). Se fijan en esta fase y se testean.

### Documentos que mandan

- `docs/00-constitucion/SPEC.md`
- `docs/01-esqueleto/SPEC.md`
