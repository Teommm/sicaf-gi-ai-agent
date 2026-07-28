from app.ai.services.openai_client import openai_provider
from app.ai.services.prompt_builder import PromptBuilder


class ChatService:

    from app.core.config.settings import settings

    @classmethod
    def chat(cls, message: str) -> str:

        client = openai_provider.client

        messages = PromptBuilder.build(message)

        from app.core.config.settings import settings

