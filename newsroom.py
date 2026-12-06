"""Small dependency-free primitives for evidence-aware news workflows."""

from dataclasses import dataclass, field
from difflib import SequenceMatcher
from hashlib import sha256
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


@dataclass
class Article:
    url: str
    title: str
    source: str
    published_at: str = ""
    text: str = ""
    sources: list[str] = field(default_factory=list)

    def normalized_url(self) -> str:
        parts = urlsplit(self.url)
        query = [(k, v) for k, v in parse_qsl(parts.query) if not k.lower().startswith("utm_")]
        return urlunsplit((parts.scheme, parts.netloc.lower(), parts.path.rstrip("/"), urlencode(query), ""))

    def fingerprint(self) -> str:
        return sha256((self.normalized_url() + self.title.casefold()).encode()).hexdigest()


def deduplicate(articles: list[Article], threshold: float = 0.86) -> list[Article]:
    """Merge exact URLs and highly similar titles while retaining provenance."""
    result: list[Article] = []
    for article in articles:
        match = next((item for item in result if item.normalized_url() == article.normalized_url() or SequenceMatcher(None, item.title.casefold(), article.title.casefold()).ratio() >= threshold), None)
        if match is None:
            article.sources = [article.source]
            result.append(article)
        else:
            if article.source not in match.sources:
                match.sources.append(article.source)
            if len(article.text) > len(match.text):
                match.text = article.text
    return result


def evidence_record(article: Article, summary: str, confidence: float) -> dict:
    return {"title": article.title, "summary": summary, "confidence": confidence, "sources": article.sources or [article.source], "url": article.normalized_url()}
