## Spec

> Estado: **Implementada** · Creada: 2026-12-07 · Aprobada: 2026-12-08 · Fase: 05b Perfil y criterios (entre Chrome y recolección)

Referencia de producto: [venturars/job-helper](https://github.com/venturars/job-helper) (formato de `profile.example.md`, `criteria.example.yaml`, idea de `profile_terms` y política de sesión). **Reescritura:** no importar ni copiar `src/job_helper`.

Va **después** de la fase 05 (Chrome y parsers) y **antes** de la 06 (recolección). Sin este contrato, la 06 no tiene `searches` ni `limits` en `Criteria`.

### Metadata

- **Componente(s) Afectado(s):** `profile.example.md`, `criteria.example.yaml`, `domain/profile_terms.py`, `domain/session_policy.py`, `domain/models.py` o `domain/criteria.py`, `infrastructure/storage/criteria.py`, `infrastructure/browser/chrome_session.py`, tests de dominio e infraestructura
- **Impacto:** Alto (cambia el contrato local de `criteria.yaml`, el uso del perfil en puntuación y la decisión de sesión)

### Requerimientos funcionales

- [x] **RF-01:** `profile.example.md` sigue la estructura de job-helper: resumen, experiencia, stack con secciones **Dominado** y **En aprendizaje**, idiomas, qué busco / qué no quiero, ejemplos ideal y descarte. Persona ficticia (Ada Martín).
- [x] **RF-02:** `domain/profile_terms.py` extrae términos de **Dominado** y **En aprendizaje** del markdown (regla propia equivalente: encabezados, separadores coma / «y»). Código nuevo en `job_finder`.
- [x] **RF-03:** `criteria.example.yaml` pasa al esquema de referencia: `searches`, `limits`, `preferences`, `exclusions`, `rubric`, `rules`, `accepted_languages`. Sustituye la plantilla corta; `criteria.ventura.example.yaml` puede desaparecer o quedar como alias de la oficial.
- [x] **RF-04:** El loader YAML carga ese esquema a un modelo `Criteria` único que alimenta shortlist (umbral desde `limits.fit_threshold`), exclusiones, rúbrica y el bloque `searches` / `limits` para la fase 06.
- [x] **RF-05:** Mapeo explícito `rubric` → pesos de dominio (stack, seniority, modality_location, salary, company_confidence, size) sumando 100; `preferences` y `rules` alimentan `Preferences` y flags existentes.
- [x] **RF-06:** La puntuación de stack puede usar `ProfileTerms.dominated` además de tecnologías del YAML (documentado en el plan).
- [x] **RF-07:** README: copiar plantillas, diferencia entre perfil narrativo y criterios operativos; no copiar rutas `.job-helper/` ni Chrome de Ventura (`data/chrome-profile` se mantiene).
- [x] **RF-08:** `domain/session_policy.py`: regla pura. Con indicador de automatización (`webdriver`) → no aceptar sesión. Sin `li_at` → primer login. Con `li_at` y sin automatización → aceptada. `ChromeSession` usa esa regla; no teclea credenciales.

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** YAML solo en `storage/`.
- [x] **RNF-02:** Migración documentada desde el YAML corto de la fase 03; tests con el nuevo `criteria.example.yaml`.
- [x] **RNF-03:** No copiar Mem0, OpenCode ni rutas `.job-helper/`. Perfil de Chrome en `data/`.
- [x] **RNF-04:** No implementar recolección ni UI de LinkedIn (fase 06). No copiar `/jobs/search/` clásico.

### Criterios de aceptación

- **Escenario 1:** Plantilla de perfil
  - **Dado que:** se lee `profile.example.md`
  - **Cuando:** se extraen términos de stack
  - **Entonces:** hay términos en dominado y en aprendizaje coherentes con el fixture

- **Escenario 2:** Criterios
  - **Dado que:** `criteria.example.yaml` al esquema largo
  - **Cuando:** carga el loader
  - **Entonces:** hay búsquedas, límites y umbral; el dominio sirve para fase 04 y 06

- **Escenario 3:** Shortlist
  - **Dado que:** perfil y criterios nuevos
  - **Cuando:** `build_daily_shortlist` con fuente falsa
  - **Entonces:** sigue en verde con mismos escenarios de la fase 04

- **Escenario 4:** Sesión
  - **Dado que:** no hay cookie `li_at` (o hay `webdriver`)
  - **Cuando:** se evalúa la política
  - **Entonces:** veredicto de primer login o rechazo de automatización, sin crash opaco

### Casos de borde y errores

- [x] **CB-01:** Perfil sin secciones Dominado/En aprendizaje: tuplas vacías, sin crash.
- [x] **CB-02:** `searches` con varias ubicaciones en un paso: error de validación (el mapa `geoId` lo cierra la fase 06).
- [x] **CB-03:** `rubric` que no suma 100: error con campo nombrado.

### Huecos

- `searches.posted_within` y nombres de ubicación se **validan contra el mapa de la fase 06** (AI job search). No duplicar aquí el mapa de job-helper (incluye Madrid no verificado en esta UI).

### Documentos que mandan

- `docs/02-dominio/SPEC.md`
- `docs/03-datos-locales/SPEC.md`
- `docs/05-chrome/SPEC.md`
- `docs/06-recoleccion/SPEC.md` (mapa geoId y UI; no se implementa aquí)
- Referencia de formato: job-helper (no fork)