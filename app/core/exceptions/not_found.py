from app.core.exceptions.base import SicafException


class NotFoundException(SicafException):

    def __init__(self, entity: str):

        super().__init__(
            message=f"{entity} not found",
            status_code=404,
        )