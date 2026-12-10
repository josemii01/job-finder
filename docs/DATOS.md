# Registro de tratamiento (uso personal)

Este documento describe **qué datos usa job-finder en tu equipo** y qué sale de la máquina. No es una DPIA formal ni una certificación de cumplimiento legal. Es un registro honesto para quien mantenga el repositorio.

## Responsable

El **titular del repositorio y del equipo** donde corre el software. El producto está pensado para **una sola persona**: no hay cuentas de usuario, ni servicio en red, ni backend compartido.

## Finalidad

Ordenar la búsqueda de empleo personal: leer ofertas en LinkedIn, puntuarlas con reglas fijas y mostrar una shortlist diaria. El software **no** candidata ni envía mensajes en tu nombre.

La base del tratamiento (interés legítimo, consentimiento, etc.) la valoras tú según tu situación. Este texto **no** sustituye asesoramiento jurídico.

## Qué datos hay y dónde

| Dato / categoría | Dónde vive | En git |
| --- | --- | --- |
| Perfil narrativo (CV resumido, stack, preferencias) | `profile.md` en la raíz del proyecto | No |
| Plantillas de carta y CV (fase 14) | `cover-letter.md`, `cv.md` (ejemplos versionados: `*.example.md`) | No |
| Criterios de búsqueda y rúbrica | `criteria.yaml` | No |
| Claves y opciones (p. ej. OpenAI) | `.env` (plantilla: `.env.example`) | No |
| Estado de ofertas vistas (id, estado, fecha UTC) | `data/offer-state.sqlite` | No (`data/`) |
| Log de pasadas (conteos, sin secretos) | `data/runs.jsonl` | No |
| Shortlist exportada (título, empresa, ubicación, puntuación, id, decisión, subnotas, señales, URL) | `data/shortlist-YYYY-MM-DD.md` (fases 12–13; decisión desde `offer-state.sqlite`) | No (`data/`) |
| Snapshots de ofertas en shortlist (título, empresa, ubicación, descripción, url) | `data/offer-snapshots/{id}.json` (fase 14) | No (`data/`) |
| Carta y CV generados para revisar | `data/applications/{id}/cover-letter.md`, `cv.md` (fase 14) | No (`data/`) |
| Configuración LLM local (fase 14; no la fase 08) | `.env`: `LOCAL_LLM_BASE_URL`, `LOCAL_LLM_MODEL` | No |
| Señal de freno manual | `data/run-block` | No |
| Puerto CDP de Chrome | `data/chrome-port` | No |
| Perfil y cookies de Chrome para LinkedIn | `data/chrome-profile/` | No |
| Vectores de memoria semántica (opcional, fase 08) | Qdrant en localhost (`data/qdrant-storage/` si usas el compose) | No |
| Presentación diaria | `notebooks/daily_shortlist.ipynb` | Sí (código de celdas **sin salidas** ejecutadas) |

### Detalle de lo que **no** se guarda en sqlite ni en el estado local

- Descripciones completas de ofertas en el sqlite de estado: solo identificador, estado (`seen`, etc.) y marca temporal.
- Cookies (`li_at` u otras), contraseñas ni tokens en `runs.jsonl` (el escritor filtra claves sensibles).
- Un campo dedicado a **contacto de contratación** (`hiring_contact`): no existe en el modelo de dominio y el código no lo extrae ni persiste.

### Notebook

La UI habitual es Jupyter con `from job_finder import bootstrap`. El `.ipynb` versionado **no debe incluir salidas** (títulos, empresas, URLs de ofertas reales). Lo que ves en pantalla al ejecutar no forma parte del historial de git si no guardas outputs.

### Ofertas de LinkedIn y terceros

Al abrir fichas, el HTML de LinkedIn puede mostrar nombres de reclutadores o equipos. El recolector guarda en memoria de la pasada campos como título, descripción, empresa y ubicación para puntuar. **No** hay persistencia específica de equipos de contratación. Si la descripción textual incluye nombres de terceros, pueden entrar en:

- la **descripción** usada en memoria (fase 08), si activas embeddings;
- lo que ves en el notebook hasta que cierres la sesión (sin guardar salidas).

## Qué sale de la máquina

### Sin fase 08 (sin `OPENAI_API_KEY`)

El flujo diario (shortlist, sqlite, logs, Chrome local) **no** envía el texto de `profile.md` ni ofertas a APIs de embeddings. Sigue habiendo uso de **LinkedIn** en el navegador con tu sesión.

### Con fase 14 (carta y CV con LLM local)

Si defines `LOCAL_LLM_BASE_URL` y `LOCAL_LLM_MODEL` y llamas a `bootstrap.generate_cover_letter` o `bootstrap.generate_personalized_cv`, el proceso envía por HTTP **solo a tu servidor local** (p. ej. llama.cpp en `127.0.0.1`):

- el texto de `cover-letter.md` o `cv.md`, `profile.md` y el snapshot de la oferta (incluida la **descripción** guardada en `data/offer-snapshots/{id}.json`).

**No** usa `OPENAI_API_KEY` de la fase 08 para carta/CV. El listado diario guarda snapshots en disco pero **no** llama al LLM hasta que ejecutes la generación. Revisa siempre los Markdown generados antes de enviarlos.

### Con fase 08 activa (memoria semántica)

Si defines `OPENAI_API_KEY` y Qdrant responde en localhost, tras listar el día el bootstrap puede:

- Enviar a **OpenAI** (`text-embedding-3-small`) el markdown de `profile.md` y, por cada oferta **evaluada** en esa pasada, el **título y la descripción** (texto embebido).
- Guardar vectores y metadatos en **Qdrant local** (Mem0, inferencia desactivada, telemetría de Mem0 desactivada en código).

**Metadatos locales** (no van al texto embebido): id de oferta, empresa, total de ajuste, `saved_at`. **No** se envía el YAML de `criteria.yaml` a embeddings.

**Qué no sale** en ese flujo:

- Contenido de `.env` ni la clave en mensajes de error al usuario.
- Cookies ni `li_at`.
- Un campo `hiring_contact` (no existe en el dominio).

OpenAI actúa como **encargado** del cálculo de embeddings. El contrato / DPA de su API se acepta en la **cuenta de OpenAI del titular**, antes de la primera llamada. **Este repositorio no guarda ni verifica** ese contrato.

## Plazos de conservación

| Soporte | Comportamiento |
| --- | --- |
| Ofertas en memoria 08 | Cada vector de oferta lleva `saved_at`. Tras **30 días**, puedes borrarlas con `bootstrap.purge_old_offers()`. El purge **no** elimina el perfil en Qdrant. |
| `data/offer-state.sqlite`, `runs.jsonl`, Chrome | Hasta que borres carpetas o ficheros bajo `data/` manualmente. |
| `profile.md`, `criteria.yaml` | Mientras los mantengas en disco. |

Los plazos anteriores reflejan lo que hace el **código**; puedes acortarlos borrando datos localmente en cualquier momento.

## Limitaciones explícitas (huecos)

- La **DPIA orientativa** está en [dpia.md](dpia.md); no certifica cumplimiento ni sustituye una evaluación formal ante la autoridad de control.
- **No se verifica aquí** el DPA con OpenAI ni las condiciones de LinkedIn.
- **No se audita** Qdrant, Mem0 ni OpenAI más allá de lo configurado en este proyecto.
- Sin fase 08, **no hay** encargado de embeddings ni transferencia de perfil/ofertas a OpenAI por esta aplicación.

Si algo de lo anterior cambia en el código, actualiza este fichero y la fase 09 en `docs/09-datos-personales/`.

## Referencias en el proyecto

- DPIA orientativa (art. 35): [dpia.md](dpia.md)
- AI Act y system card: [ai-act.md](ai-act.md), [system-card.md](system-card.md)
- Fase 03 (datos locales): `docs/03-datos-locales/SPEC.md`
- Fase 08 (memoria): `docs/08-memoria/SPEC.md`
- Spec de esta fase: `docs/09-datos-personales/SPEC.md`