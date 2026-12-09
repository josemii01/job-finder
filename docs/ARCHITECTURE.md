# Mapa de capas

Estas rutas son la única referencia válida para ubicar archivos. La plantilla se adapta al proyecto, nunca al revés.

Este fichero recoge decisiones estables y transversales del proyecto. Se escribe al crearlo y después solo cambia la parte afectada cuando una tarea cambia una de estas decisiones. Los detalles de cada tarea (nombres de operaciones, ficheros que toca, pasos de implementación) van en el plan de su fase.

## Mapa de capas

Paquete Python `job_finder` (Python 3.13). Un solo proceso local; no hay API HTTP ni varios frontends.

| Rol | Ruta o glob | Notas |
| --- | --- | --- |
| Presentación | `notebooks/` | Notebook de cuatro celdas (fase 07). Invoca **solo** `job_finder.bootstrap` (fachada, fase 07b). |
| Aplicación | `src/job_finder/application/` | Casos de uso y puertos. |
| Dominio | `src/job_finder/domain/` | Modelos, exclusiones, rúbrica, shortlist, presupuesto. |
| Infraestructura | `src/job_finder/infrastructure/` | `browser/`, `storage/`, `ai/` independientes entre sí. |
| Shared | `src/job_finder/shared/` | Rutas de proyecto, catálogo mínimo de errores. Sin negocio. |
| Platform | — | No aplica: un solo proceso en el equipo del titular; no hay carpeta. |
| Raíz de composición | `src/job_finder/bootstrap/` | Cablea loaders, estado y fuentes. Al importar, carga `.env` de la raíz (sin override). |
| Pruebas | `tests/` | Espejo por capa (`tests/domain/`, etc.). |

## Framework

| Ruta impuesta | Rol | Restricción |
| --- | --- | --- |
| `src/job_finder/domain/` | Dominio | Pydantic para modelos inmutables. Sin I/O, Playwright, YAML ni librerías de IA. |
| `src/job_finder/infrastructure/browser/` | Infraestructura | Único sitio permitido para Playwright. |
| `src/job_finder/infrastructure/storage/` | Infraestructura | Único sitio permitido para YAML. |
| `src/job_finder/infrastructure/ai/` | Infraestructura | Único sitio permitido para LangChain, LangGraph y Mem0. |
| `notebooks/` | Presentación | Invoca **solo** `job_finder.bootstrap` (fachada); no contiene reglas de puntuación ni parsers. |
| `src/job_finder/bootstrap/` | Raíz de composición | Crea adaptadores concretos. No es una capa. |

## Intensidad y organización

- Intensidad:
  - `job_finder`: completa (rúbrica, exclusiones, shortlist).
- Organización: solo por capa (un dominio: búsqueda de empleo para una persona).
- Nombres de archivo: `snake_case.py`; un tema por fichero (`exclusion.py`, `fit_score.py`).
- Unidades por archivo: una operación o un modelo principal por fichero; tipos auxiliares junto al modelo que los usa.

## Estilo de los casos de uso

Funciones fábrica: reciben dependencias y devuelven `execute`. Estilo único en todo el paquete.

## Vocabulario de operaciones

Casos de uso, métodos, rutas y clientes de API se nombran con verbos del negocio, sin nombres genéricos de CRUD ni verbos del protocolo cuando el negocio tiene un término propio (R-EST-09). El término de cada operación se toma de las que ya existen en el código; uno nuevo se fija en el plan de su fase, no aquí (R-EST-10).

- Verbo de lectura: `find`

## Errores de dominio

- Cómo se entregan: excepciones.
- Dónde vive el catálogo: `src/job_finder/shared/errors.py` (mínimo del esqueleto). Las invariantes de modelos de criterio y oferta las valida el dominio (Pydantic) y se traducen a error de negocio cuando un caso de uso las carga.
- `kind` además de VALIDATION, NOT_FOUND y CONFLICT: ninguno por ahora.
- Qué se hace fuera del dominio: la presentación (notebook) muestra el mensaje; no hay protocolo HTTP. Los logs no llevan secretos ni cookies.

Una sola forma en todos los módulos (R-ERR-05).

## Verificación de fronteras

- Herramienta: [import-linter](https://import-linter.readthedocs.io/), contratos en `pyproject.toml`.
- Instalación: grupo `dev` (`uv sync`).
- Comando: `uv run lint-imports`

**R-EST-06 (DEF)** El proyecto DEBERÍA verificar en integración continua las reglas R-GEN-04, R-DOM-01, R-PRE-04, R-SHR-01 y R-EST-02 con una herramienta automática de análisis de dependencias del ecosistema del proyecto, configurada con contratos de capas y de importaciones prohibidas sobre las rutas del mapa.

Contratos actuales: capas `bootstrap` → `infrastructure` → `application` → `domain` → `shared`; independencia de `browser`, `ai` y `storage`; Playwright, YAML y LangChain/LangGraph/Mem0 solo en su carpeta de infraestructura.

## Excepciones y decisiones

| Fecha | Regla | Decisión | Motivo |
| --- | --- | --- | --- |
| 2026-12-07 | Platform | Sin carpeta `platform/` | Proceso único local; no hay runtime compartido aparte. |
| 2026-12-07 | Presentación | `notebooks/` aún puede no existir | La presentación entra en la fase 07. |
