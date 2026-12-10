<!-- setup-compliance sha256=2c836f98e90122df3c25c01f6a32e905eb54dc6be93cce883a739a04e5053bc5 -->
# Threat model

Fecha: 2026-12-10.

## Activos

| Activo | Dónde está | Por qué importa |
| --- | --- | --- |
| Perfil y criterios | `profile.md`, `criteria.yaml` (local, fuera de git) | Datos personales y preferencias de búsqueda |
| Plantillas de candidatura | `cover-letter.md`, `cv.md` (local) | Contenido enviado a empleadores |
| Secretos y configuración | `.env`, cookies en `data/chrome-profile/` | Sesión LinkedIn, claves API, URL del LLM local |
| Estado y ofertas | `data/offer-state.sqlite`, `data/offer-snapshots/`, `data/applications/` | Historial de búsqueda y textos de ofertas |
| Sesión de navegador | Chrome dedicado vía CDP (`data/chrome-port`) | Acceso a LinkedIn con la sesión del titular |
| Vectores (opcional) | Qdrant local, embeddings vía OpenAI (fase 08) | Representaciones de perfil y descripciones de ofertas |
| Prompts al LLM local (fase 14) | HTTP a `LOCAL_LLM_BASE_URL` | Perfil, plantillas y snapshot de oferta en el mismo equipo |

Fuente: docs/DATOS.md

## Actores

| Actor | Acceso | Motivación |
| --- | --- | --- |
| Titular del repo | Completo en su equipo | Uso legítimo de la herramienta |
| Terceros en red (LinkedIn, OpenAI si fase 08) | Lo que el titular inicia en navegador o API | Servicio contratado por el usuario |
| Atacante con acceso al equipo | Lectura de `data/`, `.env`, perfil Chrome | Robo de sesión o datos personales |
| Atacante en la red local | Puerto CDP, Qdrant, LLM local si escuchan en interfaces amplias | Interceptación o abuso de servicios locales |

Fuente: docs/CONSTITUTION.md; entrevista (2026-12-10)

## Amenazas y mitigaciones

| Id | Amenaza | Activo | Mitigación |
| --- | --- | --- | --- |
| T-01 | Inyección de instrucciones en descripción de oferta que llega al LLM local | Generación carta/CV | Revisión humana obligatoria antes de enviar; snapshots en disco para auditar; no ejecución automática de candidaturas |
| T-02 | Fuga de datos personales en respuestas del LLM o logs | Perfil, ofertas | LLM por defecto en localhost; sin envío automático a terceros; `runs.jsonl` filtra claves sensibles; no versionar `data/` |
| T-03 | Envenenamiento de datos (oferta maliciosa en shortlist) | Puntuación y snapshots | Fuente única controlada (LinkedIn en sesión manual); export y snapshots para inspección; bloqueo manual con `data/run-block` |
| T-04 | Robo de sesión LinkedIn (perfil Chrome o cookies) | `data/chrome-profile/` | Carpeta fuera de git; equipo personal; login manual; no almacenar contraseñas en el código |
| T-05 | Fuga por embeddings a OpenAI (fase 08) | Título y descripción de ofertas | Opcional; requiere `OPENAI_API_KEY` explícita; documentado en DATOS.md; titular decide activarlo |
| T-06 | Exposición de CDP o Qdrant en la LAN | Chrome / vectores | Mantener servicios en `127.0.0.1`; no exponer puertos en redes públicas |
| T-07 | Commit accidental de secretos o datos | Git público | `.gitignore` para `.env`, `data/`, perfiles; plantillas `*.example`; revisar diff antes de push |

Fuente: docs/DATOS.md; docs/ARCHITECTURE.md; entrevista (2026-12-10)

## Riesgo residual

Uso de LinkedIn y, si se activa, APIs externas (OpenAI) dependen del titular y de esos proveedores. El LLM local puede alucinar o filtrar contexto si el modelo o el prompt no se configuran bien: la mitigación es revisión humana de cartas y CV. El titular acepta estos riesgos en un despliegue personal.

Fuente: entrevista (2026-12-10)

Documento orientativo: no certifica cumplimiento ni es asesoramiento jurídico.
