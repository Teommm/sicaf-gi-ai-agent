from abc import ABC, abstractmethod


class BaseAgent(ABC):
    """
    Clase base para todos los agentes de SICAF-GI.
    """

    name: str

    description: str

    @abstractmethod
    def execute(self, message: str) -> str:
        """
        Ejecuta una tarea del agente.
        """
        pass