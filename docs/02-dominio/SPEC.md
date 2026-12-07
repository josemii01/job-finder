## Spec

> Estado: **Implementada** · Creada: 2026-12-06 · Aprobada: 2026-12-07 · Fase: 02 Dominio

### Metadata

- **Componente(s) Afectado(s):** `src/job_finder/domain/`, `tests/domain/`, `docs/ARCHITECTURE.md`
- **Impacto:** Alto

### Requerimientos funcionales

- [x] **RF-00:** Existe `docs/ARCHITECTURE.md` (plantilla `layered-architecture-guideline`): mapa de capas del esqueleto, sin `Por decidir` en las rutas. Se escribe **antes** del código de dominio.
- [x] **RF-01:** Modelos inmutables de criterio, oferta, subnotas y shortlist (`frozen=True`, sin campos extra).
- [x] **RF-02:** `exclude_offer` descarta por título, descripción, tecnologías, idiomas exigidos, seniority, empresas, sectores o tipo de contrato.
- [x] **RF-03:** Seis subnotas 0–100: stack, seniority, modalidad y ubicación, salario, confianza de empresa, tamaño. Total = suma ponderada. Los pesos suman 100.
- [x] **RF-04:** Shortlist: ofertas con total ≥ umbral, ordenadas de mayor a menor, como máximo cinco.
- [x] **RF-05:** Presupuesto de volumen: tope de búsquedas y de ofertas abiertas.
- [x] **RF-06:** Deduplicación por identificador de oferta.
- [x] **RF-07:** Si no hay salario publicado, ese criterio no penaliza cuando la regla lo dice.

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** Dominio sin I/O, sin Playwright, sin YAML, sin modelos de IA.
- [x] **RNF-02:** Puntuación determinista: misma oferta y mismos criterios → misma nota.
- [x] **RNF-03:** Sin navegador ni ficheros en esta fase.

### Criterios de aceptación

- **Escenario 0:** Mapa
  - **Dado que:** el esqueleto de la fase 01 está en verde
  - **Cuando:** se lee `docs/ARCHITECTURE.md`
  - **Entonces:** hay rutas para shared, domain, application, infrastructure (browser, storage, ai), bootstrap, presentación (`notebooks/`) y tests; comando de fronteras `uv run lint-imports`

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

- [x] **CB-01:** Rúbrica que no suma 100: el modelo de criterios no carga.
- [x] **CB-02:** Ninguna oferta supera el umbral: shortlist vacía.
- [x] **CB-03:** Dos ofertas con el mismo id: una sola.

### Huecos

Ninguno. Fórmulas de subnota (contrato de tests en esta fase):

- **Stack:** si no hay tecnologías exigidas en criterios, 100. Si las hay: `round(100 * coincidencias / exigidas)`, coincidencia por igualdad insensible a mayúsculas tras recortar espacios. Sin bonus por tecnologías extra de la oferta.
- **Seniority:** se normaliza título y campo de seniority de la oferta a una banda: `intern` (intern, internship, becario, beca), `junior` (junior, jr), `mid` (mid, middle, mid-level, intermedio), `senior` (senior, sr), `staff` (staff, principal, lead). Orden: intern < junior < mid < senior < staff. Misma banda que `preferences.desired_seniority`: 100. Una banda de diferencia: 50. Dos o más: 0. Oferta sin banda reconocible: 40.
- **Modalidad y ubicación:** 100 si la modalidad de la oferta está en las aceptadas **y** (la oferta es remota y remoto está aceptado, **o** la ubicación de la oferta contiene alguna ubicación aceptada, comparación insensible a mayúsculas). Si no: 0.
- **Salario:** sin salario publicado: 100 si `missing_salary_does_not_penalize` es verdadero; si es falso, 50. Con salario: 100 si el mínimo publicado ≥ mínimo aceptado y el máximo publicado (o el único valor) ≤ máximo aceptado; 0 si el máximo publicado < mínimo aceptado; 70 si el mínimo publicado > máximo aceptado.
- **Confianza de empresa:** 100 si el nombre de empresa coincide (insensible a mayúsculas) con una de confianza; 0 si coincide con una de desconfianza; 50 si no está en ninguna lista. Vacías ambas listas: 50.
- **Tamaño:** 100 si el tamaño de la oferta está en los tamaños preferidos; 50 si el tamaño no viene; 0 si viene y no está en la lista. Lista de tamaños preferidos vacía: 50.

Pesos: los seis de `criteria` deben sumar 100 (CB-01). Total = suma de (subnota × peso / 100), redondeo al entero más cercano.

### Documentos que mandan

- `docs/00-constitucion/SPEC.md`
- `docs/01-esqueleto/SPEC.md`
- `docs/ARCHITECTURE.md` (tras TASK-02 de esta fase)
