## Plan

### Análisis de impacto

- **Archivos nuevos:** `docs/13-decisiones-manuales-y-export-rico/*`
- **Archivos modificados:** `shortlist_export.py`, `export_daily_shortlist.py`, notebook, tests export y notebook, `CONFIGURACION.md`, `docs/DATOS.md`, `docs/README.md`, `README.md`

### Diseño técnico

1. Ampliar `ShortlistMarkdownItem` con `offer_id`, `location`, `notes` (dict), `signals` (tuple).
2. `write_shortlist_markdown`: sección `### n. título` y lista de campos; `format_notes` legible (claves ordenadas).
3. Notebook paso 4: una línea `Id: …`; paso 5: dict + bucle condicional.
4. Tests de regresión para plantilla rica y contrato notebook.

### Ronda 1

Docs fase 13 + enlaces índice.

### Ronda 2

Export rico + paso 4/5 notebook.

### Ronda 3

Tests, CONFIGURACION, DATOS, ROUNDS.md, SPEC implementada.