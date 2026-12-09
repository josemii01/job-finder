## Spec

> Estado: **Implementada** · Creada: 2026-12-09 · Fase: 14 Documentos de candidatura (carta y CV con IA local)

Va **después** de la fase 13. Añade dos capacidades independientes pero compartidas: **carta de presentación** y **CV** personalizados por oferta, a partir de plantillas Markdown locales y un **modelo local** (Qwen3.5-9B vía llama.cpp). El software **genera ficheros para revisar**; no envía candidaturas ni escribe en LinkedIn.

### Metadata

- **Componente(s) Afectado(s):** `application/` (casos de uso y puertos), `infrastructure/ai/` (cliente chat local), `infrastructure/storage/` (snapshots y escritura de documentos), `bootstrap/` (`generate_cover_letter`, `generate_personalized_cv`, lectura de settings), `bootstrap/list_daily_shortlist.py` (persistir snapshots), `notebooks/daily_shortlist.ipynb` (paso 7), plantillas en raíz, `.env.example`, `CONFIGURACION.md`, `docs/DATOS.md`
- **Impacto:** Medio (nuevo flujo de datos personales hacia LLM local; sin cambio de rúbrica ni recolector)

### Modelo local (fuera del paquete Python)

- El titular ejecuta **llama.cpp** (u otro servidor compatible **OpenAI API** `/v1/chat/completions`) cargando el GGUF.
- **Ejemplo en este equipo** (solo documentación local, no versionar la ruta en código):  
  `C:\Users\Jose Miguel\Documents\IA\Modelos\HuggingFace\hub\models--axteam--Qwen3.5-9B-GGUF\snapshots\557d48d08797c03394db2877c14a76d094def3ed\Qwen3.5-9B-Q4_K_M.gguf`
- `job-finder` **no** abre el fichero `.gguf`; solo llama por HTTP a `LOCAL_LLM_BASE_URL` con `LOCAL_LLM_MODEL`. Cómo arrancar el servidor con ese GGUF va en `CONFIGURACION.md`.

### Requerimientos funcionales — carta de presentación

- [x] **RF-A01:** Plantilla versionada `cover-letter.example.md`; copia local `cover-letter.md` (gitignored), mismo patrón que `profile.md`.
- [x] **RF-A02:** `bootstrap.generate_cover_letter(offer_id)` devuelve la ruta del fichero escrito.
- [x] **RF-A03:** Entrada: `cover-letter.md`, `profile.md`, snapshot de la oferta en `data/offer-snapshots/{offer_id}.json` (véase RF-C01).
- [x] **RF-A04:** Salida: `data/applications/{offer_id}/cover-letter.md` (sobrescribe si existe).
- [x] **RF-A05:** El prompt exige **mantener la estructura** de la plantilla y **no inventar** experiencia, formación ni fechas que no figuren en plantilla o perfil; tono profesional en español salvo que la plantilla indique otro idioma.

### Requerimientos funcionales — CV

- [x] **RF-B01:** Plantilla versionada `cv.example.md`; copia local `cv.md` (gitignored).
- [x] **RF-B02:** `bootstrap.generate_personalized_cv(offer_id)` devuelve la ruta del fichero escrito.
- [x] **RF-B03:** Mismas entradas que RF-A03 salvo plantilla `cv.md`.
- [x] **RF-B04:** Salida: `data/applications/{offer_id}/cv.md` (sobrescribe si existe).
- [x] **RF-B05:** Mismas reglas de honestidad que RF-A05 (priorizar reorganización y énfasis según la oferta, no datos ficticios).

### Requerimientos funcionales — snapshots y listado

- [x] **RF-C01:** Tras una pasada exitosa de `list_daily_shortlist` (caso de uso que produce `Shortlist`), persistir en `data/offer-snapshots/{id}.json` un snapshot por cada ítem de la **shortlist** (máx. 5): `id`, `title`, `company`, `location`, `description`, `url` (URL de ficha LinkedIn cuando aplique).
- [x] **RF-C02:** Sin snapshot para un `offer_id` → error claro (`DailyShortlistError` o equivalente), sin llamar al LLM.
- [x] **RF-C03:** Snapshots solo para ítems de la shortlist de esa pasada; no reconstruir descripción desde sqlite (sqlite sigue sin descripción).

### Requerimientos funcionales — notebook y fachada

- [x] **RF-D01:** **Paso 7** del notebook: documentación + ejemplo que llama `generate_cover_letter` y/o `generate_personalized_cv` para un `offer_id` del paso 4 (sin generar por defecto para todas las ofertas).
- [x] **RF-D02:** Solo `from job_finder import bootstrap` en el notebook; sin imports de dominio, infraestructura ni Playwright.
- [x] **RF-D03:** Errores (sin plantilla, sin `.env` de LLM, servidor caído, timeout) → mensaje seguro; sin trazas con datos de oferta ni rutas secretas en excepciones mostradas al usuario.

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** Cliente chat y dependencias de inferencia solo en `infrastructure/ai/`. Cliente HTTP vía SDK `openai` con `base_url` local; **no** usar `OPENAI_API_KEY` de la fase 08 para carta/CV.
- [x] **RNF-02:** Variables en `.env` (plantilla en `.env.example`): al menos `LOCAL_LLM_BASE_URL`, `LOCAL_LLM_MODEL`; opcional `LOCAL_LLM_TIMEOUT_S`. La ruta al `.gguf` es para arranque manual del servidor, no obligatoria en el paquete.
- [x] **RNF-03:** Tests con doble de LLM y `tmp_path`; sin servidor real ni LinkedIn en CI.
- [x] **RNF-04:** `data/offer-snapshots/`, `data/applications/`, `cover-letter.md` y `cv.md` no se versionan.
- [x] **RNF-05:** No candidaturas automáticas, no pegado en formularios LinkedIn, no PDF/DOCX en esta fase.

### Criterios de aceptación

- **Escenario 1 — Snapshot**
  - **Dado que:** una pasada devuelve shortlist con al menos un ítem
  - **Cuando:** termina `list_daily_shortlist`
  - **Entonces:** existe `data/offer-snapshots/{id}.json` con `description` no vacía si la oferta la tenía en memoria

- **Escenario 2 — Carta**
  - **Dado que:** plantilla, perfil, snapshot y servidor local activos
  - **Cuando:** `bootstrap.generate_cover_letter(offer_id)`
  - **Entonces:** existe `data/applications/{offer_id}/cover-letter.md` con contenido Markdown; la función devuelve esa ruta

- **Escenario 3 — CV**
  - **Dado que:** igual que escenario 2 con `cv.md`
  - **Cuando:** `bootstrap.generate_personalized_cv(offer_id)`
  - **Entonces:** existe `data/applications/{offer_id}/cv.md`

- **Escenario 4 — Notebook**
  - **Cuando:** se leen las celdas del notebook
  - **Entonces:** hay paso 7 con los símbolos de generación; sin salidas ejecutadas en git

### Casos de borde y errores

- [x] **CB-01:** `offer_id` ausente en snapshots → mensaje que indica listar de nuevo.
- [x] **CB-02:** Servidor local no responde → mensaje tipo «revisa que llama.cpp esté en marcha y LOCAL_LLM_BASE_URL».
- [x] **CB-03:** Respuesta vacía del modelo → error de validación, no escribir fichero vacío.
- [x] **CB-04:** Descripción muy larga: truncar en prompt con límite documentado (p. ej. 12 000 caracteres) sin fallar en silencio.

### Huecos

- Export PDF o Word.
- Generar documentos para ofertas que no estén en la última shortlist sin volver a listar.
- Usar OpenAI en la nube para carta/CV (solo local en esta fase).

### Documentos que mandan

- `docs/CONSTITUTION.md` (el humano candidata)
- `docs/13-decisiones-manuales-y-export-rico/SPEC.md` (shortlist enriquecida e ids)
- `docs/08-memoria/SPEC.md` (separación OpenAI embeddings vs chat local)
- `docs/07b-bootstrap-notebook/SPEC.md` (fachada bootstrap)
- `docs/DATOS.md` (registro de tratamiento)