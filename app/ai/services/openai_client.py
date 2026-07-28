from openai import OpenAI

from app.core.config.settings import settings


class OpenAIProvider:
    """
    Encapsula toda la comunicación con OpenAI.
    """

    def __init__(self):
        self._client = None

    @property
    def client(self) -> OpenAI:

        if self._client is None:

            if not settings.OPENAI_API_KEY.strip():
                raise RuntimeError(
                    "OPENAI_API_KEY no está configurada en el archivo .env"
                )

            self._client = OpenAI(
                api_key=settings.OPENAI_API_KEY
            )

        return self._client


openai_provider = OpenAIProvider()