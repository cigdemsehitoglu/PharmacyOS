# Shared ETL logging configuration

import logging
from pathlib import Path

from src.etl.common.config import LOG_DIR


def setup_logger(
    name: str = "pharmacy_etl",
    log_level: int = logging.INFO,
) -> logging.Logger:
    """
    Configure a logger that writes to both console and a log file.
    """

    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(log_level)

    # Avoid duplicate handlers if logger is initialized more than once.
    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)

    # File handler
    log_file = Path(LOG_DIR) / "etl.log"
    file_handler = logging.FileHandler(
        log_file,
        encoding="utf-8",
    )
    file_handler.setLevel(log_level)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger


if __name__ == "__main__":
    logger = setup_logger()

    logger.info("ETL logging system initialized.")
    logger.warning("This is a test warning.")
    logger.error("This is a test error.")
