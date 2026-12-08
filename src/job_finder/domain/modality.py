from job_finder.domain.text_match import fold, in_list

REMOTE_LABELS = frozenset({"remote", "remoto", "fully remote", "100% remote"})


def is_remote(modality: str | None) -> bool:
    if modality is None:
        return False
    return (
        fold(modality) in REMOTE_LABELS
        or "remote" in fold(modality)
        or "remoto" in fold(modality)
    )


def modality_accepted(modality: str | None, accepted: tuple[str, ...]) -> bool:
    if modality is None:
        return False
    if in_list(modality, accepted):
        return True
    if is_remote(modality) and any(is_remote(item) for item in accepted):
        return True
    return False


def modality_from_location(location: str) -> str | None:
    folded = fold(location)
    if not folded:
        return None
    if "remoto" in folded or "remote" in folded:
        return "remote"
    if "híbrido" in folded or "hibrido" in folded or "hybrid" in folded:
        return "hybrid"
    return None


def effective_modality(offer_modality: str | None, location: str) -> str | None:
    if offer_modality and fold(offer_modality):
        return offer_modality
    return modality_from_location(location)


def location_matches(location: str, accepted_locations: tuple[str, ...]) -> bool:
    folded_location = fold(location)
    if not folded_location:
        return False
    return any(
        fold(item) in folded_location for item in accepted_locations if fold(item)
    )
