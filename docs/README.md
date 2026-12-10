# Documentos de trabajo

Constitución del proyecto: [CONSTITUTION.md](CONSTITUTION.md). Contribución: [CONTRIBUTING.md](CONTRIBUTING.md). DPIA orientativa: [dpia.md](dpia.md). AI Act: [ai-act.md](ai-act.md). System card: [system-card.md](system-card.md). Seguridad: [security.md](security.md). Inventario de datos: [DATOS.md](DATOS.md).

Cada fase tiene su spec, su plan y sus tasks. Cómo se implementa una fase (sin reescribir esos tres, sin git automático): [CICLO.md](CICLO.md). No hay issues ni pull requests de GitHub para el ciclo. Git solo cuando lo pida la persona.

Se trabaja **una fase cada vez**, en este orden. Tras Chrome (05) va **05b** (perfil y criterios al estilo job-helper, reescritura). Luego recolección (06) y notebook (07). La **07b** unifica la API del notebook (`from job_finder import bootstrap`). La 08 y la 09 son opcionales. El producto usable llega al cerrar la 07; la 07b es el contrato de presentación. La **10** cierra el listado con LinkedIn real (tras 09 o en paralelo si ya usas ofertas reales). La 04 ya vale con ofertas de ejemplo, sin LinkedIn. Las fases **11**, **12** y **13** son extras de notebook (decidir + resumen; abrir ficha y exportar Markdown; paso 5 manual y export rico); la 12 depende de la 11; la 13 de la 12.

| Fase | Carpeta | Qué cierra |
| --- | --- | --- |
| 00 | [00-constitucion](00-constitucion/) | Objetivo, alcance y principios |
| 01 | [01-esqueleto](01-esqueleto/) | Paquete, capas y verificación |
| 02 | [02-dominio](02-dominio/) | Mapa de capas (`ARCHITECTURE.md`), exclusiones, rúbrica y top 5 |
| 03 | [03-datos-locales](03-datos-locales/) | Perfil, criterios, estado y bloqueo |
| 04 | [04-shortlist-falsa](04-shortlist-falsa/) | Shortlist con ofertas de ejemplo |
| 05 | [05-chrome](05-chrome/) | Chrome dedicado y parsers (AI job search) |
| 05b | [05b-perfil-criterios](05b-perfil-criterios/) | Perfil, `criteria.yaml` largo y política de sesión |
| 06 | [06-recoleccion](06-recoleccion/) | Recolector LinkedIn `/jobs/search-results/` y freno |
| 07 | [07-notebook](07-notebook/) | Notebook de cuatro celdas |
| 07b | [07b-bootstrap-notebook](07b-bootstrap-notebook/) | Fachada `job_finder.bootstrap` para el notebook |
| 08 | [08-memoria](08-memoria/) | Mem0 / Qdrant (opcional) |
| 09 | [09-datos-personales](09-datos-personales/) | Registro de tratamiento en [DATOS.md](DATOS.md) (opcional) |
| 10 | [10-correcciones-listado-real](10-correcciones-listado-real/) | Correcciones y listado real desde el notebook (Chrome auto, DOM ES, puntuación) |
| 11 | [11-decisiones-y-resumen](11-decisiones-y-resumen/) | Marcar decisión (descartar / aplicado / pendiente) y resumen de la pasada |
| 12 | [12-abrir-y-exportar](12-abrir-y-exportar/) | Abrir la ficha en Chrome dedicado y exportar la shortlist a Markdown |
| 13 | [13-decisiones-manuales-y-export-rico](13-decisiones-manuales-y-export-rico/) | Paso 5 con dict de decisiones (sin marcar por defecto) y Markdown con más campos |
| 14 | [14-documentos-candidatura](14-documentos-candidatura/) | Carta y CV personalizados por oferta (plantillas `.md`, IA local Qwen3.5-9B vía llama.cpp) |

En cada carpeta: `SPEC.md`, `PLAN.md`, `TASKS.md`. Las casillas se marcan en el `TASKS.md` de esa fase.
