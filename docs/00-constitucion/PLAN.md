## Plan

### Análisis de impacto

- **Archivos a modificar:** `docs/README.md` si el índice no apunta a esta fase
- **Archivos a crear:** `docs/00-constitucion/SPEC.md`, `PLAN.md`, `TASKS.md`; opcional `docs/CONSTITUTION.md`

### Diseño técnico

No hay código. El texto de constitución puede quedarse en esta spec o extraerse a `docs/CONSTITUTION.md` si se vuelve la referencia permanente.

### Estrategia de testing

- **Unitarios:** No aplica
- **Lógica de negocio:** No aplica
- **UI:** No aplica
- **Punta a punta:** No aplica
- **Comando:** No aplica

### Riesgos y mitigaciones

- **Riesgo:** copiar job-helper con GPL-3 → **Mitigación:** reescribir; la constitución lo dice.

### Capas

No aplica.

### Traducción a tests

- **Escenario 1:** Constitución presente → Comprobación de concepto
- **Escenario 2:** Fuera de alcance → Comprobación de concepto

### Comprobación de concepto

- **Documento:** `docs/00-constitucion/SPEC.md` (o `docs/CONSTITUTION.md`)
  - **Tiene que decir:** una persona, local, sin login automático ni candidaturas, ciclo en `docs/`
  - **Código:** no aplica

### Estilo

Prosa en español, concreta.

### Ronda 1

Redactar constitución y dejar esta carpeta como fase 00 cerrable.
