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


def location_matches(location: str, accepted_locations: tuple[str, ...]) -> bool:
    folded_location = fold(location)
    if not folded_location:
        return False
    return any(
        fold(item) in folded_location for item in accepted_locations if fold(item)
    )
