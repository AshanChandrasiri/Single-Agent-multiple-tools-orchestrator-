import logging

from langchain_openai import OpenAIEmbeddings

from app.core.config import get_settings

logger = logging.getLogger(__name__)


class EmbeddingService:
    def __init__(self) -> None:
        self.settings = get_settings()
        self._client: OpenAIEmbeddings | None = None

    @property
    def client(self) -> OpenAIEmbeddings | None:
        if not self.settings.openai_api_key:
            return None

        if self._client is None:
            self._client = OpenAIEmbeddings(
                model=self.settings.openai_embedding_model,
                dimensions=self.settings.embedding_dimensions,
                api_key=self.settings.openai_api_key.get_secret_value(),
            )

        return self._client

    def embed_text(self, text: str) -> list[float] | None:
        if not text.strip():
            return None

        if self.client is None:
            logger.info("OPENAI_API_KEY is not set; skipping embedding generation.")
            return None

        return self.client.embed_query(text)
