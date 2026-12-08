## Spec

> Estado: **Implementada** · Creada: 2026-12-08 · Aprobada: 2026-12-08 · Fase: 13 Decisiones manuales y export Markdown rico

Va **después** de la fase 12. Mejora la **experiencia del notebook** (paso 5 sin marcar ofertas por defecto) y el **contenido** de `data/shortlist-YYYY-MM-DD.md`. No cambia `mark_offer`, rúbrica ni recolector LinkedIn.

### Metadata

- **Componente(s) Afectado(s):** `notebooks/daily_shortlist.ipynb`, `infrastructure/storage/shortlist_export.py`, `bootstrap/export_daily_shortlist.py`, `CONFIGURACION.md`, `docs/DATOS.md`
- **Impacto:** Bajo (presentación y plantilla Markdown)

### Requerimientos funcionales

- [x] **RF-01:** Paso 4 del notebook imprime `item.id` junto al resto de campos de cada ítem.
- [x] **RF-02:** Paso 5: texto explica `rechazado`, `aplicado`, `pendiente`; la celda lista `n. id título`; `decisions = {}` vacío por defecto; solo llama `mark_offer` para ids presentes en el dict; si el dict está vacío, mensaje claro sin escribir sqlite.
- [x] **RF-03:** Export Markdown por ítem incluye título (encabezado), empresa, ubicación (omitida si vacía), total, id, subnotas, señales y URL; mantiene fecha y `summary` de la vista; vacío como en fase 12.
- [x] **RF-04:** Notebook solo `from job_finder import bootstrap`; sin salidas versionadas.

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** Tests `tmp_path` y lectura del notebook JSON; sin LinkedIn en CI.
- [x] **RNF-02:** `data/shortlist-*.md` sigue en `.gitignore` vía `data/`.

### Criterios de aceptación

- **Escenario 1:** Ejecutar paso 5 con `decisions = {}` no llama a `mark_offer` (comportamiento documentado en celda).
- **Escenario 2:** Export con ítem completo escribe id, location, notes y signals en el fichero.
- **Escenario 3:** Test de notebook exige `decisions =` y no el patrón `items[0]` + `pendiente` automático.

### Casos de borde y errores

- [x] **CB-01:** Ubicación vacía: línea omitida en Markdown.
- [x] **CB-02:** `signals` vacío: texto `ninguna` en export.

### Huecos

Fuera de alcance: corregir empresa duplicada en scraping; widgets Jupyter; cambiar semántica de `pendiente`.

### Documentos que mandan

- `docs/12-abrir-y-exportar/SPEC.md` (export base)
- `docs/11-decisiones-y-resumen/SPEC.md` (decisiones)