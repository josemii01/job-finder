## Spec

> Estado: **Implementada** · Creada: 2026-12-06 · Aprobada: 2026-12-08 · Fase: 08 Memoria (opcional)

### Metadata

- **Componente(s) Afectado(s):** `infrastructure/ai/`, `application/semantic_memory.py`, `application/purge_old_offers.py`
- **Impacto:** Medio

### Requerimientos funcionales

- [x] **RF-01:** Memoria semántica local (Mem0 + Qdrant). Al guardar, sin inferencia: no extrae hechos ni usa el chat.
- [x] **RF-02:** Se envía a embeddings el **texto de `profile.md`** (secciones de la fase 05b, no el YAML de criterios) y el título y la descripción de cada oferta evaluada. Id, empresa, URL y total son metadatos locales, no van en el texto enviado. Proveedor: **OpenAI** (`text-embedding-3-small`), no la API OpenCode de job-helper.
- [x] **RF-03:** El contacto de contratación no se persiste ni se envía.
- [x] **RF-04:** Cada oferta guardada lleva `saved_at`. A los 30 días queda bloqueada. El purge a mano borra las que ya cumplieron el plazo de conservación acordado.
- [x] **RF-05:** La shortlist funciona igual si esta fase no se hace.
- [x] **RF-06:** El notebook **no** importa `infrastructure.ai` ni Mem0. `purge_old_offers` se expone como `bootstrap.purge_old_offers`. Si se cablea memoria en el listado, es **dentro** de `list_daily_shortlist` / runner, no en celdas. Qdrant se levanta en terminal, fuera del notebook (sin quinta celda de compose).

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** LangChain/LangGraph/Mem0 solo en `ai/`.
- [x] **RNF-02:** Qdrant en localhost. Telemetría de Mem0 desactivada.
- [x] **RNF-03:** Tests sin Qdrant real (dobles).

### Criterios de aceptación

- **Escenario 1:** Guardar
  - **Dado que:** se evaluó una oferta
  - **Cuando:** se escribe en memoria
  - **Entonces:** hay vector y metadatos; no hay `hiring_contact`

- **Escenario 2:** Purge
  - **Dado que:** hay ofertas con `saved_at` fuera de plazo
  - **Cuando:** corre el purge
  - **Entonces:** `removed` cuenta solo esas; el perfil no se toca

- **Escenario 3:** Sin esta fase
  - **Dado que:** no hay adaptador de memoria
  - **Cuando:** se lista el día
  - **Entonces:** la shortlist de la fase 04/07 sigue saliendo

### Casos de borde y errores

- [x] **CB-01:** Oferta sin `saved_at`: el purge no la borra.
- [x] **CB-02:** Error de API de embeddings: no se filtra la clave en la traza (relanzar sin causa).

### Huecos

Ninguno. Proveedor de embeddings: **OpenAI**, modelo `text-embedding-3-small`. Clave `OPENAI_API_KEY` en `.env` (no versionada). El caso de uso no lee `.env`; `AiSettings` llega por parámetro desde bootstrap. Sin este proveedor no se activa la fase 08.

### Documentos que mandan

- `docs/00-constitucion/SPEC.md`
- `docs/04-shortlist-falsa/SPEC.md`
- `docs/05b-perfil-criterios/SPEC.md`
- `docs/07b-bootstrap-notebook/SPEC.md` (el notebook sigue solo con la fachada bootstrap)