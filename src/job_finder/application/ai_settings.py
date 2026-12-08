from dataclasses import dataclass


@dataclass(frozen=True)
class AiSettings:
    openai_api_key: str
    qdrant_url: str = "http://127.0.0.1:6333"
    collection: str = "job_finder"
