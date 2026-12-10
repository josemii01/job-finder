<!-- setup-compliance sha256=2388806261164684b64d3a882f1c09710888d6efd13621a3a952f76bcd5a976b -->
# Clasificación según el AI Act

Reglamento (UE) 2024/1689, CELEX 32024R1689. Fecha: 2026-12-10.

## Sistema evaluado

- **Descripción:** herramienta local (`job_finder`) que recoge ofertas de LinkedIn (UI AI job search), las puntúa con reglas fijas frente al perfil y criterios del titular, y mantiene una shortlist diaria. La puntuación es determinista. Opcionalmente: embeddings con OpenAI (`text-embedding-3-small`) y Mem0/Qdrant local (fase 08), sin inferencia de chat en Mem0; generación de borradores de carta y CV con un LLM en HTTP local (fase 14, p. ej. llama.cpp), siempre con revisión humana antes de enviar.
- **Rol de la persona responsable:** responsable del despliegue y del tratamiento de datos (titular en un solo equipo). No hay proveedor que comercialice el sistema a terceros.

Fuente: docs/CONSTITUTION.md; README.md; pyproject.toml

## Categoría propuesta

- **Categoría:** riesgo mínimo.
- **Motivo:** Finalidad de apoyo personal a la búsqueda de empleo; la puntuación valora ofertas, no clasifica personas. No encaja en prácticas prohibidas ni en los sistemas de alto riesgo del anexo III en el uso previsto. Los modelos opcionales (embeddings, borradores de texto) no sustituyen la decisión del titular sobre candidaturas.
- **Artículos y anexos:** art. 5; art. 6.1 y 6.2 con anexos I y III; art. 6.3 y 6.4; art. 50 revisado por la fase 14.

Fuente: entrevista (2026-12-10)

## Recorrido de la clasificación

| Paso | Pregunta | Respuesta | Artículo |
| --- | --- | --- | --- |
| 1 | Prácticas prohibidas | No: sin manipulación subliminal, biometría masiva, emociones ni puntuación social. | art. 5 |
| 2 | Producto del anexo I | No: no es componente de seguridad de producto armonizado. | art. 6.1, anexo I |
| 3 | Ámbito del anexo III | No: no evalúa candidatos ni decide contratación; ordena ofertas para una persona. | art. 6.2, anexo III |
| 4 | Excepciones | No aplica: el paso 3 no dio alto riesgo. | art. 6.3 y 6.4 |
| 5 | Transparencia | Uso no orientado al público general. Fase 14 genera texto borrador que el titular revisa; no hay chat con consumidores ni deepfakes. | art. 50 |

Si un modelo pasara a candidatar automáticamente o a decidir sobre personas sin revisión humana, hay que repetir los pasos 3 y 5.

Fuente: docs/CICLO.md; docs/14-documentos-candidatura/SPEC.md; entrevista (2026-12-10)

## Obligaciones asociadas

Para la categoría de riesgo mínimo, el Reglamento no impone el capítulo III de obligaciones de sistemas de alto riesgo. Códigos de conducta y alfabetización en IA son voluntarios; no se afirma que el proyecto los cumpla.

Fuente: Reglamento (UE) 2024/1689

## Siguiente revisión

Al activar o cambiar fase 08 (proveedor de embeddings), fase 14 (modelo o prompt de carta/CV), automatizar candidaturas, añadir usuarios distintos del titular, o desplegar como servicio en red.

Fuente: docs/ARCHITECTURE.md; CONFIGURACION.md; entrevista (2026-12-10)

Documento orientativo: no certifica cumplimiento ni es asesoramiento jurídico.
