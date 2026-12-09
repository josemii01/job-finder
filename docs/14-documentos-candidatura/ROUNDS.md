# Rondas — fase 14 Documentos de candidatura

## Ronda 1

- Plantillas `cover-letter.example.md` y `cv.example.md` en raíz.
- `.gitignore`, `.env.example` (`LOCAL_LLM_*`) y `CONFIGURACION.md` (llama.cpp / Qwen3.5-9B).

## Ronda 2

- `OfferSnapshot`, puerto `OfferSnapshotStore`, JSON en `data/offer-snapshots/{id}.json`.
- Integración al final de `list_daily_shortlist`; tests con `tmp_path`.

## Ronda 3

- `LocalLlmClient`, `OpenAiCompatibleLocalChat`, settings en bootstrap.
- Casos de uso compartidos; `generate_cover_letter` / `generate_personalized_cv` → `data/applications/{id}/`.
- Tests con doble de LLM (sin red).

## Ronda 4

- Notebook paso 7; `docs/DATOS.md`; tests de notebook y paquete.
- `pytest`, `ruff check`, `lint-imports`; SPEC **Implementada** y TASKS cerradas.