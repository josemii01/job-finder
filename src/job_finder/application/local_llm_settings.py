from pydantic import BaseModel, ConfigDict


class LocalLlmSettings(BaseModel):
    model_config = ConfigDict(frozen=True)

    base_url: str
    model: str
    timeout_s: float = 120.0
