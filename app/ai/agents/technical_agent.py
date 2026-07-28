from app.ai.agents.base_agent import BaseAgent
from app.ai.services.chat_service import ChatService


class TechnicalAgent(BaseAgent):

    name = "technical"

    description = "Agente especializado en desarrollo de software."

    def execute(self, message: str) -> str:

        return ChatService.chat(message)