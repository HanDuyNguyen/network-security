import os
import logging

FILE_NAME = "logs.log"
LOG_FOLDER = "log"
os.makedirs(LOG_FOLDER, exist_ok=True)

LOG_PATH = os.path.join(LOG_FOLDER, FILE_NAME)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(filename)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(LOG_PATH),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
