from app.core.logging.logger import logger
from app.core.exceptions.not_found import NotFoundException

logger.info("Core cargado correctamente")

try:
    raise NotFoundException("User")

except Exception as e:
    print(e)