<!-- setup-compliance sha256=a7c08fa5136c9a0fbcfa75ef9518a0445906c7d5f83cc0750151801def08ae07 -->
# System card

Fecha: 2026-12-10.

## Descripción del sistema

Paquete Python `job_finder` en un único equipo: Chrome dedicado por CDP (`data/chrome-profile/`), recolección en LinkedIn AI job search, dominio con puntuación determinista, persistencia local (`data/offer-state.sqlite`, `runs.jsonl`, snapshots y exportaciones Markdown). Presentación habitual vía Jupyter (`notebooks/daily_shortlist.ipynb`) con fachada `job_finder.bootstrap`. Sin servicio multiusuario ni API pública.

Componentes opcionales: Qdrant local y Mem0 con embeddings OpenAI (fase 08); servidor LLM compatible OpenAI en localhost para carta y CV (fase 14). Ver `deploy/qdrant/docker-compose.yml` y `CONFIGURACION.md`.

Fuente: docs/ARCHITECTURE.md; README.md; docs/CONSTITUTION.md

## Uso previsto y fuera de uso

- **Uso previsto:** ayudar a una persona a priorizar ofertas de empleo, exportar shortlist, abrir fichas y redactar borradores de candidatura tras revisión.
- **Usuarios:** el titular del repositorio en su máquina.
- **Fuera de uso:** login o candidatura automática, mensajes a empresas sin el titular, perfil Chrome personal compartido, despliegue SaaS o varios usuarios, confiar en cartas/CV generados sin leerlos.

Fuente: docs/CONSTITUTION.md; entrevista (2026-12-10)

## Modelos y datos

**Modelos (terceros o locales):** dependencia `openai` en `pyproject.toml` para embeddings si fase 08 activa; LLM local vía `LOCAL_LLM_*` en fase 14. La rúbrica de ajuste no usa modelos. No hay pesos `.gguf` versionados ni entrenamiento propio: no hay `model-card.md` ni `data-card.md`.

**Datos:** perfil y criterios locales; ofertas y texto de LinkedIn; estado y snapshots bajo `data/` (fuera de git). Detalle en `docs/DATOS.md` y `docs/dpia.md`.

Cambiar proveedor de embeddings, modelo local o alcance de fase 14 obliga a revisar esta ficha con `docs/ai-act.md`, `docs/dpia.md` y `docs/security.md`.

Fuente: pyproject.toml; docs/DATOS.md; .env.example

## Evaluación

Verificación local: `uv run pytest`, `ruff check`, `ruff format --check`, `lint-imports` (README). Pruebas de shortlist y LinkedIn usan fixtures HTML; no llaman a LinkedIn, OpenAI ni LLM real salvo pruebas explícitas del desarrollador.

No hay métricas de calidad de selección de ofertas en producción: el titular valida resultados manualmente. No hay registro local de trazas tipo Langfuse declarado en el proyecto.

Fuente: README.md; entrevista (2026-12-10)

> **Hueco:** monitoreo local de trazas (p. ej. Langfuse) no declarado ni activo.

## Limitaciones y riesgos

Selectores y UI de LinkedIn pueden cambiar; la sesión depende de cookies en Chrome dedicado. La puntuación sigue reglas configurables: cambiar `criteria.yaml` altera la shortlist. Fase 14 puede alucinar o filtrar contexto en cartas/CV: mitigación = revisión humana (constitución). Terceros en descripciones de ofertas: ver `docs/dpia.md`. Amenazas técnicas: `docs/security.md`.

Fuente: docs/security.md; docs/dpia.md; docs/ai-act.md; entrevista (2026-12-10)

Documento orientativo: no certifica cumplimiento ni es asesoramiento jurídico.
