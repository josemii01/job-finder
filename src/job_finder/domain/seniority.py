from job_finder.domain.text_match import fold

BANDS: tuple[str, ...] = ("intern", "junior", "mid", "senior", "staff")

_BAND_INDEX = {name: index for index, name in enumerate(BANDS)}

_TOKENS: tuple[tuple[str, str], ...] = (
    ("internship", "intern"),
    ("intern", "intern"),
    ("becario", "intern"),
    ("beca", "intern"),
    ("junior", "junior"),
    ("jr", "junior"),
    ("mid-level", "mid"),
    ("middle", "mid"),
    ("intermedio", "mid"),
    ("mid", "mid"),
    ("senior", "senior"),
    ("sr", "senior"),
    ("principal", "staff"),
    ("staff", "staff"),
    ("lead", "staff"),
)


def seniority_band(text: str | None) -> str | None:
    if text is None:
        return None
    folded = fold(text)
    if not folded:
        return None
    for token, band in sorted(_TOKENS, key=lambda pair: len(pair[0]), reverse=True):
        if token in folded.split() or token == folded or f" {token} " in f" {folded} ":
            return band
        if token in folded:
            return band
    return None


def band_distance(left: str | None, right: str | None) -> int | None:
    if left is None or right is None:
        return None
    if left not in _BAND_INDEX or right not in _BAND_INDEX:
        return None
    return abs(_BAND_INDEX[left] - _BAND_INDEX[right])
