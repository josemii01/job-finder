from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from job_finder.application.application_document_writer import (
    ApplicationDocumentKind,
    ApplicationDocumentWriter,
)
from job_finder.application.local_llm_client import LocalLlmClient
from job_finder.application.offer_snapshot_store import OfferSnapshotStore
from job_finder.application.profile_source import ProfileSource
from job_finder.application.template_source import TemplateKind, TemplateSource
from job_finder.shared.errors import DomainError, not_found_error, validation_error

DESCRIPTION_TRUNCATE_CHARS = 12_000

_MAX_OUTPUT_TOKENS: dict[TemplateKind, int] = {
    "cover_letter": 2048,
    "cv": 3072,
}

_SYSTEM_PROMPT = """\
Eres un asistente de redacción para candidaturas de empleo.
Responde solo con Markdown válido, en español profesional salvo que la plantilla \
indique otro idioma.
Mantén la estructura y secciones de la plantilla del usuario.
No inventes experiencia, formación, fechas, empresas ni logros que no aparezcan \
en la plantilla o en el perfil.
Reorganiza y enfatiza según la oferta sin añadir datos ficticios.
Sé conciso: carta ~una página; CV ~dos páginas equivalentes. No repitas bloques.\
"""


def _truncate_description(text: str) -> str:
    if len(text) <= DESCRIPTION_TRUNCATE_CHARS:
        return text
    return text[:DESCRIPTION_TRUNCATE_CHARS] + "\n\n[… descripción truncada …]"


def _build_user_prompt(
    *,
    template: str,
    profile: str,
    snapshot,
    document_label: str,
) -> str:
    description = _truncate_description(snapshot.description or "")
    return f"""\
Genera un {document_label} personalizado para esta oferta.

## Plantilla (conserva estructura)

{template}

## Perfil del candidato

{profile}

## Oferta

- id: {snapshot.id}
- título: {snapshot.title}
- empresa: {snapshot.company}
- ubicación: {snapshot.location}
- url: {snapshot.url}

## Descripción de la oferta

{description}
"""


def create_generate_application_document(
    kind: TemplateKind,
    *,
    template_source: TemplateSource,
    profile_source: ProfileSource,
    snapshot_store: OfferSnapshotStore,
    llm_client: LocalLlmClient,
    document_writer: ApplicationDocumentWriter,
) -> Callable[[str], Path]:
    doc_kind: ApplicationDocumentKind = kind
    labels = {
        "cover_letter": "carta de presentación",
        "cv": "CV en Markdown",
    }

    def execute(offer_id: str) -> Path:
        normalized_id = offer_id.strip()
        if not normalized_id:
            raise validation_error(
                code="offer.id_empty",
                message="offer id cannot be empty",
                field="offer_id",
            )
        snapshot = snapshot_store.load(normalized_id)
        if snapshot is None:
            raise not_found_error(
                code="snapshot.missing",
                message=(
                    "no offer snapshot for this id; run list_daily_shortlist again "
                    "so the shortlist is saved under data/offer-snapshots/"
                ),
                path=normalized_id,
            )
        try:
            template = template_source.load(kind)
            profile = profile_source.load()
            user_prompt = _build_user_prompt(
                template=template,
                profile=profile,
                snapshot=snapshot,
                document_label=labels[kind],
            )
            content = llm_client.complete(
                system=_SYSTEM_PROMPT,
                user=user_prompt,
                max_tokens=_MAX_OUTPUT_TOKENS[kind],
            )
        except DomainError:
            raise
        except Exception as exc:
            raise validation_error(
                code="document.generation_failed",
                message="could not generate application document",
                field=kind,
            ) from exc
        if not content.strip():
            raise validation_error(
                code="document.empty",
                message="local LLM returned empty document",
                field=kind,
            )
        return document_writer.write(normalized_id, doc_kind, content)

    return execute
