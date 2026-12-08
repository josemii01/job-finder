import re
from html.parser import HTMLParser

from job_finder.domain.models import DomainModel

_ABOUT_COMPANY_PREFIX = "JobDetails_AboutTheCompany_"


class OfferDetail(DomainModel):
    offer_id: str
    description: str
    company_about: str
    signals: tuple[str, ...] = ()


class _OfferDetailParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._offer_id = ""
        self._description_parts: list[str] = []
        self._company_parts: list[str] = []
        self._signal_parts: list[str] = []
        self._capture: str | None = None
        self._about_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {key: (value or "") for key, value in attrs}
        if tag == "a":
            href = attr_map.get("href", "")
            match = re.search(r"/jobs/view/(\d+)", href)
            if match and not self._offer_id:
                self._offer_id = match.group(1)
        if tag == "div" and attr_map.get("data-testid") == "expandable-text-box":
            self._capture = "description"
            return
        componentkey = attr_map.get("componentkey", "")
        if componentkey.startswith(_ABOUT_COMPANY_PREFIX):
            self._capture = "company"
            self._about_depth = 1
            return
        if self._about_depth > 0:
            self._about_depth += 1
        if tag == "li" and attr_map.get("data-testid") == "job-detail-signal":
            self._capture = "signal"

    def handle_endtag(self, tag: str) -> None:
        if self._capture == "description" and tag == "div":
            self._capture = None
        if self._about_depth > 0 and tag == "div":
            self._about_depth -= 1
            if self._about_depth == 0 and self._capture == "company":
                self._capture = None
        if self._capture == "signal" and tag == "li":
            self._capture = None

    def handle_data(self, data: str) -> None:
        text = data.strip()
        if not text or self._capture is None:
            return
        if self._capture == "description":
            self._description_parts.append(text)
        elif self._capture == "company":
            self._company_parts.append(text)
        elif self._capture == "signal":
            self._signal_parts.append(text)

    def build(self) -> OfferDetail:
        return OfferDetail(
            offer_id=self._offer_id,
            description=" ".join(self._description_parts).strip(),
            company_about=" ".join(self._company_parts).strip(),
            signals=tuple(self._signal_parts),
        )


def extract_offer_detail(html: str) -> OfferDetail:
    parser = _OfferDetailParser()
    parser.feed(html)
    parser.close()
    return parser.build()
