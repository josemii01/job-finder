def fold(value: str) -> str:
    return value.strip().casefold()


def contains_term(haystack: str, term: str) -> bool:
    needle = fold(term)
    if not needle:
        return False
    return needle in fold(haystack)


def equals_ignore_case(left: str, right: str) -> bool:
    return fold(left) == fold(right)


def in_list(value: str | None, items: tuple[str, ...]) -> bool:
    if value is None or not fold(value):
        return False
    folded = fold(value)
    return any(fold(item) == folded for item in items)


def any_term_in_text(text: str, terms: tuple[str, ...]) -> bool:
    return any(contains_term(text, term) for term in terms)


def any_item_in_list(values: tuple[str, ...], items: tuple[str, ...]) -> bool:
    return any(in_list(value, items) for value in values)
