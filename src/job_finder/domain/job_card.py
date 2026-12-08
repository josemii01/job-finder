import re
from html.parser import HTMLParser

from job_finder.domain.models import DomainModel

_JOB_CARD_KEY_PREFIX = "job-card-component-ref-"
_VIEW_HREF_RE = re.compile(r"/jobs/view/(\d+)")


class JobCard(DomainModel):
    id: str
    title: str
    company: str
    location: str


class _JobCardParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._cards: list[JobCard] = []
        self._depth = 0
        self._active: dict[str, str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {key: (value or "") for key, value in attrs}
        if tag == "div":
            componentkey = attr_map.get("componentkey", "")
            if componentkey.startswith(_JOB_CARD_KEY_PREFIX):
                offer_id = componentkey.removeprefix(_JOB_CARD_KEY_PREFIX)
                if self._active is not None and self._active["id"] == offer_id:
                    return
                self._active = {
                    "id": offer_id,
                    "title": attr_map.get("aria-label", "").strip(),
                    "company": "",
                    "location": "",
                }
                self._depth = 1
                return
        if self._active is None:
            return
        if self._depth > 0:
            self._depth += 1
        if tag == "a" and not self._active["id"]:
            href = attr_map.get("href", "")
            match = _VIEW_HREF_RE.search(href)
            if match:
                self._active["id"] = match.group(1)
        if tag == "span" and attr_map.get("data-testid") == "job-card-company":
            self._active["company"] = attr_map.get("aria-label", "").strip()
        if tag == "span" and attr_map.get("data-testid") == "job-card-location":
            self._active["location"] = attr_map.get("aria-label", "").strip()

    def handle_endtag(self, tag: str) -> None:
        if self._active is None or self._depth <= 0:
            return
        self._depth -= 1
        if self._depth == 0 and tag == "div":
            card = self._active
            self._active = None
            if card["id"] and card["title"]:
                self._cards.append(
                    JobCard(
                        id=card["id"],
                        title=card["title"],
                        company=card["company"],
                        location=card["location"],
                    )
                )

    def handle_data(self, data: str) -> None:
        if self._active is None:
            return
        text = data.strip()
        if not text:
            return
        if not self._active["title"] and self._depth > 1:
            self._active["title"] = text
            return
        if not self._active["company"] and self._depth > 1:
            if not self._active["location"] and "," in text:
                self._active["location"] = text
            elif not self._active["company"]:
                self._active["company"] = text


def extract_job_cards(html: str) -> tuple[JobCard, ...]:
    parser = _JobCardParser()
    parser.feed(html)
    parser.close()
    return tuple(parser._cards)
