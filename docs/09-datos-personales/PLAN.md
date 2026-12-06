## Plan

### Análisis de impacto

- **Archivos a crear:** `docs/dpia.md` y/o `docs/DATOS.md` (nombres a elegir), enlace desde README
- **Archivos a modificar:** README; constitución si hay que alinear plazos

### Diseño técnico

No hay APIs. El texto tiene que coincidir con el código de storage, recolector y memoria.

### Estrategia de testing

- **Unitarios:** No aplica
- **Lógica de negocio:** No aplica
- **UI:** No aplica
- **Punta a punta:** No aplica
- **Comando:** No aplica

### Riesgos y mitigaciones

- **Riesgo:** copiar la DPIA de job-helper como si fuera propia → **Mitigación:** redactar la de esta persona y esta app.

### Capas

Documentación.

### Traducción a tests

- **Escenario 1:** Trazabilidad → Comprobación de concepto
- **Escenario 2:** Limitaciones (DPA no verificado en el repo, sin DPIA formal) → Comprobación de concepto

### Comprobación de concepto

- **Documento:** el de esta fase
  - **Tiene que decir:** responsable, categorías, qué se envía, plazos, OpenAI si 08, sin DPIA formal
  - **Código:** loaders, estado sqlite, semantic_memory si existe

### Estilo

Español, sin jerga de más, sin afirmar certificaciones.

### Ronda 1

Redactar el documento y enlazarlo en README.
