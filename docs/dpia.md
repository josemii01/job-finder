<!-- setup-compliance sha256=1e4bec053f8716608f0c1087248b0f80ccdb0ffee7c55d12a035f9a69afa22d7 -->
# Evaluación de impacto en la protección de datos (DPIA)

Reglamento (UE) 2016/679, art. 35. Fecha: 2026-12-10.

## Datos del proyecto

- **Rol en el tratamiento:** responsable (titular del repositorio y del equipo donde corre el software).
- **Interesados:** el propio titular; en descripciones de ofertas de LinkedIn pueden figurar datos de terceros (p. ej. reclutadores) sin fichero dedicado a contactos de contratación.
- **Categorías especiales:** no previstas en el diseño; el titular controla el contenido local de `profile.md`.
- **Estado de la DPIA:** documento orientativo en este fichero; no sustituye asesoramiento jurídico ni una DPIA formal ante la autoridad de control.

Fuente: docs/CONSTITUTION.md, sección «Datos personales»

## 1. Descripción del tratamiento y sus fines

**Finalidad:** ordenar la búsqueda de empleo personal: recolectar ofertas desde LinkedIn (sesión del titular), puntuarlas con reglas fijas, mantener shortlist diaria y, opcionalmente, generar borradores de carta y CV para revisión humana.

**Datos del titular:** perfil narrativo (`profile.md`), criterios (`criteria.yaml`), plantillas de candidatura, estado de ofertas (`data/offer-state.sqlite`), logs agregados (`data/runs.jsonl`), snapshots y documentos en `data/applications/`, sesión Chrome (`data/chrome-profile/`).

**Datos de terceros:** texto de ofertas (título, empresa, ubicación, descripción) y posibles nombres en descripciones; no se persiste un campo `hiring_contact`.

**Sistemas:** Python local, Chrome dedicado (CDP), SQLite y ficheros bajo `data/`; opcional Qdrant + OpenAI embeddings (fase 08); opcional LLM HTTP local (fase 14).

**Destinatarios / transferencias:** LinkedIn (navegador del titular); OpenAI solo si el titular activa fase 08; servidor LLM local solo en la máquina del titular.

Fuente: docs/DATOS.md; docs/CONSTITUTION.md

## 2. Necesidad y proporcionalidad

El tratamiento se limita a un **único titular** en un **equipo local**, sin servicio multiusuario. El sqlite guarda identificador y estado de oferta, no la descripción completa en estado persistente. Los datos sensibles no se versionan en git (`.gitignore`). La puntuación informa al titular; **no** hay candidatura automática ni mensajes automatizados.

**Base jurídica** (interés legítimo, consentimiento con LinkedIn/OpenAI, etc.): la debe fijar el titular según su situación; el proyecto no la impone en código.

**Conservación:** purge opcional de vectores a 30 días (`bootstrap.purge_old_offers()`); resto de `data/` hasta borrado manual; ver tabla en DATOS.md.

Fuente: docs/DATOS.md; entrevista (2026-12-10)

> **Hueco:** base jurídica concreta por tratamiento (RGPD 6) no fijada en documentación del proyecto.

## 3. Riesgos para los derechos de los interesados

| Riesgo | Probabilidad | Gravedad | Ítem y artículo |
| --- | --- | --- | --- |
| Recogida o retención por encima de lo necesario para la búsqueda | Media | Media | DP-01; RGPD 5 |
| Tratamiento sin base jurídica documentada | Media | Alta | DP-02; RGPD 6 |
| Envío de perfil u ofertas a encargados (OpenAI) sin contrato/DPA verificado por el titular | Baja (solo fase 08) | Alta | DP-10; RGPD 28 |
| Pérdida de confidencialidad (`.env`, `data/`, perfil Chrome) en el equipo | Media | Alta | DP-11; RGPD 32 |
| Datos de terceros en descripciones sin finalidad clara | Media | Baja | DP-01; RGPD 5 |
| Percepción de decisión automatizada sobre el titular (puntuación) sin revisión humana al candidatar | Baja | Media | DP-08; RGPD 22 |

Fuente: .agents/skills/data-protection-guideline/assets/checklist.md; docs/DATOS.md; entrevista (2026-12-10)

## 4. Medidas previstas

| Riesgo | Medida | Estado |
| --- | --- | --- |
| Minimización | Estado sqlite sin descripción completa; filtros en `runs.jsonl`; ejemplos versionados sin datos reales | Implementada en código |
| Base jurídica | Registro en DATOS.md; titular documenta su elección fuera del repo si aplica | Hueco documental |
| Encargados OpenAI | Solo con `OPENAI_API_KEY` explícita; DATOS.md recuerda DPA de la cuenta del titular; no se envía `criteria.yaml` a embeddings | Parcial (depende del titular) |
| Seguridad local | `.gitignore` de `.env` y `data/`; login LinkedIn manual; sin credenciales en código | Implementada |
| Terceros en ofertas | Sin campo de contacto de contratación; snapshots para revisión antes de usar textos | Implementada |
| Puntuación / candidatura | Principio constitucional: el humano candidata; revisión de cartas/CV generados | Política de producto |

Fuente: docs/CONSTITUTION.md; docs/DATOS.md; docs/security.md; entrevista (2026-12-10)

## Registro local de trazas

- **Monitoreo local de trazas:**
- **Dónde se guardan:**
- **Retención documentada:**
- **Ámbito y acceso:**

Fuente: entrevista (2026-12-10)

> **Hueco:** el proyecto no declara ni activa monitoreo local de trazas (p. ej. Langfuse).

## Revisión

El titular del repositorio revisa esta evaluación cuando cambie el alcance (nuevos encargados, servicio en red, multiusuario), las fases 08/14 u opciones en `.env`, o el contenido de `profile.md` / flujos LinkedIn. Tras cambios relevantes en código, actualizar `docs/DATOS.md` y este fichero si aplica.

Fuente: docs/09-datos-personales/SPEC.md; entrevista (2026-12-10)

Documento orientativo: no certifica cumplimiento ni es asesoramiento jurídico.
